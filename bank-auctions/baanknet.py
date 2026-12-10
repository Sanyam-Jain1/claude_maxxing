"""
BAANKNET bank-auction miner (single file).

BAANKNET (baanknet.com) is the e-auction portal that India's public-sector banks
use to sell properties seized under SARFAESI / DRT orders. Its public listing
API returns every auction round since mid-2024. A property that shows up in
several rounds did not sell in the earlier ones, so the auction history tells
us how often bank auctions fail and how far the reserve price gets cut.

Usage:
    python baanknet.py fetch   DATA_DIR      # download all auction rounds (resumable)
    python baanknet.py props   DATA_DIR      # download current property listings
    python baanknet.py analyze DATA_DIR OUT_DIR   # failure rates, bank table, zombies, deals
    python baanknet.py notices DATA_DIR OUT_DIR   # OCR sale notices (needs pdftoppm + tesseract)
    python baanknet.py history PROPERTY_ID        # one property's auction history, live

No login is needed; robots.txt allows everything. Requests are sequential-ish
(a few threads) to stay polite.
"""
import json, os, re, subprocess, sys, tempfile, time, threading
from concurrent.futures import ThreadPoolExecutor

import requests

API = "https://baanknet.com/api/v1"
HDR = {"User-Agent": "Mozilla/5.0 (research)", "Content-Type": "application/json"}
CAP = 10000          # Elasticsearch result window: page*limit must stay <= 10000
LIMIT = 100          # max page size the API honours

# Fields we keep from each auction record (the raw ones are ~3 KB each). Borrower names and
# customer ids are deliberately not kept.
KEEP = """auctionId auctionFrom auctionTo emd reservePrice incrementPrice auctionStatus
propertyDetailId propertyUniqueId departmentId pincode cityId cityName stateId stateName
districtId districtName locality address propertyPossessionType propertyType propertySubType
propertyTypeId propertySubTypeId typeOfAction propertyBankId propertyBankName propertyBranchName
carpetAreaSqft builtupAreaSqft measurementAbb propertyHeading""".split()

_local = threading.local()


def session():
    if not hasattr(_local, "s"):
        _local.s = requests.Session()
        _local.s.headers.update(HDR)
    return _local.s


def post(path, body, tries=5):
    for i in range(tries):
        try:
            r = session().post(API + path, json=body, timeout=90)
            if r.status_code == 200:
                return r.json()["data"]
        except Exception:  # network hiccup: back off and retry
            pass
        time.sleep(2 ** i)
    raise RuntimeError(f"failed {path} {body}")


def auctions(search, sort=None, page=1, limit=LIMIT):
    body = {"auctionStatus": "all", "limit": limit, "page": page, "search": search}
    if sort:
        body["sort"] = {"type": sort}
    d = post("/auction/detail/auction-listing", body)
    return d["total"], [x.get("_source", x) for x in d["data"]]


def slim(r):
    out = {k: r.get(k) for k in KEEP}
    if out.get("address"):
        out["address"] = out["address"][:500]
    docs = r.get("auctionDocuments") or []
    out["notice"] = docs[0]["filepath"] if docs else None
    out["cta"] = (r.get("cta") or {}).get("text")
    return out


def pull_all_pages(search, sort=None):
    """Fetch up to 10,000 records for one query."""
    total, first = auctions(search, sort, 1)
    pages = min(total, CAP) // LIMIT + (1 if min(total, CAP) % LIMIT else 0)
    rows = list(first)
    with ThreadPoolExecutor(3) as ex:
        for _, recs in ex.map(lambda p: auctions(search, sort, p), range(2, pages + 1)):
            rows.extend(recs)
    return total, rows


def leaves():
    """Split the whole index into queries that each return < 10,000 rows
    (state -> property type -> sub-type). Leaves still capped are marked."""
    out = []
    for s in range(1, 41):
        t, _ = auctions({"stateId": s}, limit=1)
        if t == 0:
            continue
        if t < CAP:
            out.append(({"stateId": s}, False)); continue
        for pt in range(1, 6):
            t2, _ = auctions({"stateId": s, "propertyTypeId": pt}, limit=1)
            if t2 == 0:
                continue
            if t2 < CAP:
                out.append(({"stateId": s, "propertyTypeId": pt}, False)); continue
            subs = [x["propertySubTypeId"] for x in session().get(
                f"{API}/property/masters/property-subtype/{pt}", params={"langId": 1},
                timeout=60).json()["data"]["propertySubType"]]
            for st in subs:
                q = {"stateId": s, "propertyTypeId": pt, "propertySubTypeId": st}
                t3, _ = auctions(q, limit=1)
                if t3:
                    out.append((q, t3 >= CAP))
    return out


def fetch(data_dir):
    os.makedirs(data_dir, exist_ok=True)
    path = os.path.join(data_dir, "auctions.jsonl")
    done_path = os.path.join(data_dir, "done_queries.txt")
    done = set(open(done_path).read().split("\n")) if os.path.exists(done_path) else set()
    plan = leaves()
    print(f"{len(plan)} leaf queries, {sum(c for _, c in plan)} capped", flush=True)
    for q, capped in plan:
        key = json.dumps(q, sort_keys=True)
        if key in done:
            continue
        rows = {}
        if not capped:
            _, recs = pull_all_pages(q)
            rows.update({r["auctionId"]: r for r in recs})
        else:
            # Read the capped leaf from both price ends; then fill any gap city by city.
            _, lo = pull_all_pages(q, "pricelowtohigh")
            _, hi = pull_all_pages(q, "pricehightolow")
            rows.update({r["auctionId"]: r for r in lo + hi})
            gap = max(r["reservePrice"] or 0 for r in lo) < min(r["reservePrice"] or 0 for r in hi)
            if gap:
                cities = {r["cityId"] for r in lo + hi if r.get("cityId")}
                for c in sorted(cities):
                    qc = dict(q, cityId=c)
                    t, recs = pull_all_pages(qc)
                    if t >= CAP:
                        _, recs2 = pull_all_pages(qc, "pricehightolow")
                        recs += recs2
                    rows.update({r["auctionId"]: r for r in recs})
            print(f"  capped {q}: {len(rows)} rows, gap={gap}", flush=True)
        with open(path, "a") as f:
            for r in rows.values():
                f.write(json.dumps(slim(r)) + "\n")
        with open(done_path, "a") as f:
            f.write(key + "\n")
        print(f"{q}: {len(rows)}", flush=True)


def props(data_dir):
    """Current property listings (has the bank's own 'propertyPrice' alongside reserve)."""
    path = os.path.join(data_dir, "properties.jsonl")
    seen = set()
    with open(path, "w") as f:
        for s in range(1, 41):
            for pt in range(1, 6):
                for sort in ("pricelowtohigh", "pricehightolow"):
                    page = 1
                    while True:
                        d = post("/property/detail/property-filter", {
                            "search": {"stateId": s, "propertyTypeId": pt},
                            "sort": {"type": sort}, "page": page, "limit": LIMIT})
                        recs = [x["_source"] for x in d["data"]]
                        for r in recs:
                            if r["propertyDetailId"] not in seen:
                                seen.add(r["propertyDetailId"])
                                r.pop("photos", None); r.pop("videos", None)
                                f.write(json.dumps(r) + "\n")
                        if len(recs) < LIMIT or page * LIMIT >= min(d["total"], CAP):
                            break
                        page += 1
                    if d["total"] < CAP:
                        break  # one sort direction was enough
            print(s, len(seen), flush=True)


def history(pid):
    """Print one property's full auction history, live from BAANKNET (for spot checks)."""
    _, recs = pull_all_pages({"propertyDetailId": int(pid)})
    for x in sorted(recs, key=lambda x: x["auctionFrom"]):
        status = "cancelled" if x["auctionStatus"] != 1 else ""
        print(x["auctionFrom"][:10], f"Rs {x['reservePrice']:>14,.0f}", x["auctionId"], status)
    if recs:
        x = recs[0]
        print(x["propertyBankName"], "|", x["propertySubType"], "|", x["cityName"], x["stateName"],
              f"| {len(recs)} auctions | https://baanknet.com/property-detail/{pid}")


# ----------------------------------------------------------------------------- sale notices
# Sale notices are scanned PDFs on the BAANKNET CDN. OCR them (pdftoppm + tesseract) and pull
# out the borrower's outstanding dues and anything that hints at litigation or encumbrances.


CDN = "https://cdn.baanknet.com/"
AMT = r"(?:Rs\.?|INR|₹|\?)\s*([\d]{1,3}(?:[,\s]\d{2,3})+(?:\.\d{1,2})?|\d{5,}(?:\.\d{1,2})?)"
FLAGS = r"(S\.?\s?A\.?\s?No|Securiti[sz]ation Application|stay|pending (?:before|in)|litigation|" \
        r"W\.?P\.?\s?No|O\.?S\.?\s?No|sub ?judice|tenant|occupied|encroach)"


def notice_text(path, cache):
    os.makedirs(cache, exist_ok=True)
    txt = os.path.join(cache, re.sub(r"\W", "_", path) + ".txt")
    if os.path.exists(txt):
        return open(txt).read()
    with tempfile.TemporaryDirectory() as d:
        pdf = os.path.join(d, "n.pdf")
        open(pdf, "wb").write(requests.get(CDN + path, timeout=120).content)
        text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
        if len(text.strip()) < 200:  # scanned: OCR the first 3 pages
            text = ocr_pages(pdf, d, ["pdftoppm", "-r", "150", "-l", "3", "-png", pdf, os.path.join(d, "p")])
        if len(text.strip()) < 200:  # some scans render blank: OCR the embedded images instead
            text = ocr_pages(pdf, d, ["pdfimages", "-j", "-l", "3", pdf, os.path.join(d, "i")])
    open(txt, "w").write(text)
    return text


def ocr_pages(pdf, d, cmd):
    for f in os.listdir(d):
        if f.endswith((".png", ".jpg", ".ppm", ".pbm")):
            os.remove(os.path.join(d, f))
    subprocess.run(cmd, capture_output=True)
    imgs = sorted(f for f in os.listdir(d) if f.endswith((".png", ".jpg", ".ppm", ".pbm")))
    return "\n".join(subprocess.run(["tesseract", os.path.join(d, f), "-"], capture_output=True,
                                    text=True).stdout for f in imgs)


def notice_facts(text):
    flat = re.sub(r"\s+", " ", text)
    dues = []
    for m in re.finditer(r"(?i)(outstanding|dues of|due of|amount due|recovery of|secured debt|liabilities|sum of)", flat):
        window = flat[m.end(): m.end() + 160]
        if re.search(r"(?i)increment|earnest|EMD|reserve", window[:60]):
            continue
        for a in re.finditer(AMT, window):
            try:
                dues.append(float(re.sub(r"[,\s]", "", a.group(1))))
            except ValueError:
                pass
    enc = re.search(r"(?i)encumbrance[^.]{0,160}", flat)
    flags = sorted({m.group(0).lower() for m in re.finditer("(?i)" + FLAGS, flat)})
    snips = [flat[max(0, m.start() - 80): m.end() + 120] for m in re.finditer("(?i)" + FLAGS, flat)][:3]
    return {"dues": max(dues) if dues else None, "encumbrance": enc.group(0) if enc else None,
            "flags": ", ".join(flags), "flag_snippets": " | ".join(snips), "chars": len(flat)}


def _ocr_one(args):
    path, cache = args
    try:
        return path, notice_facts(notice_text(path, cache))
    except Exception as e:
        return path, {"error": str(e)[:100]}


def notices(data_dir, out_dir, n=400, seed=7):
    """OCR (a) the notice of the first held round of a random sample of properties whose
    outcome is known, and (b) the latest notice of every property on the deals shortlist."""
    import pandas as pd
    from multiprocessing import Pool
    os.environ["OMP_THREAD_LIMIT"] = "1"
    cache = os.path.join(data_dir, "notice_cache")
    df = load(data_dir)
    asof = pd.Timestamp.now(tz="Asia/Kolkata").normalize()
    r = rounds(df, asof)
    first = r[(r["n"] == 1) & r["held"] & (r["date"] < asof - pd.Timedelta(days=120)) & r["notice"].notna()]
    sample = first.sample(min(n, len(first)), random_state=seed)
    nxt = r.set_index(["pid", "n"])["reservePrice"]
    sample["next_reserve"] = [nxt.get((p, 2)) for p in sample["pid"]]
    deals = pd.read_csv(os.path.join(out_dir, "deals.csv"))
    last = r.sort_values("date").groupby("pid").tail(1).set_index("pid")
    dl = last.loc[last.index.intersection(deals["pid"].head(80))].reset_index()
    jobs = [(p, cache) for p in pd.concat([sample["notice"], dl["notice"]]).dropna().unique()]
    with Pool(4) as pool:
        facts = dict(pool.map(_ocr_one, jobs, chunksize=2))
    cols = ["pid", "auctionId", "date", "reservePrice", "bank", "stateName", "propertySubType",
            "propertyPossessionType", "relisted", "notice"]
    for name, frame in (("notice_sample.csv", sample), ("deal_notices.csv", dl)):
        f = frame[cols + (["next_reserve"] if "next_reserve" in frame else [])].copy()
        f = f.join(pd.DataFrame([facts.get(x, {}) for x in f["notice"]], index=f.index))
        f["reserve_to_dues"] = f["reservePrice"] / f["dues"]
        f["notice"] = CDN + f["notice"]
        # OCR snippets can contain borrowers' names: keep them out of the saved files.
        f.drop(columns=["flag_snippets", "encumbrance"], errors="ignore").to_csv(
            os.path.join(out_dir, name), index=False)
        frame.join(pd.DataFrame([facts.get(x, {}) for x in frame["notice"]], index=frame.index)).to_csv(
            os.path.join(cache, "_" + name), index=False)  # full version stays with the raw data
    s = pd.read_csv(os.path.join(out_dir, "notice_sample.csv"))
    ok = s[(s["dues"] > 1e4) & (s["reserve_to_dues"].between(0.01, 500))]
    print(f"sample {len(s)}, dues read for {len(ok)}")
    print("reserve/dues quantiles", ok["reserve_to_dues"].quantile([.1, .25, .5, .75, .9]).round(2).to_dict())
    ok = ok.assign(band=pd.cut(ok["reserve_to_dues"], [0, 0.5, 1, 2, 1000],
                               labels=["<0.5x", "0.5-1x", "1-2x", ">2x"]))
    ok["same_next"] = (ok["next_reserve"] - ok["reservePrice"]).abs() < 0.005 * ok["reservePrice"]
    print(ok.groupby("band", observed=True).agg(n=("pid", "size"), failed=("relisted", "mean"),
          relisted_same_price=("same_next", "sum")).round(3))


# ----------------------------------------------------------------------------- analysis

def load(data_dir):
    import pandas as pd
    df = pd.read_json(os.path.join(data_dir, "auctions.jsonl"), lines=True)
    df = df.drop_duplicates("auctionId")
    df["date"] = pd.to_datetime(df["auctionFrom"], utc=True).dt.tz_convert("Asia/Kolkata")
    df["bank"] = df["propertyBankName"].str.replace(" Limited", "").str.strip()
    df["pid"] = link_relists(df)
    return df


def link_relists(df):
    """Some banks relist a property under a new listing id. Treat two listings as the same
    property when they share the bank and either the bank's own property reference or the
    full address + PIN code, were never auctioned on the same day (same-day listings at one
    address are separate lots) and carry similar reserve prices. Returns the newest listing id for each property."""
    held = df[df["auctionStatus"] == 1]
    days = held.groupby("propertyDetailId")["date"].apply(lambda s: set(s.dt.date)).to_dict()
    price = held.groupby("propertyDetailId")["reservePrice"].median().to_dict()
    parent = {i: i for i in df["propertyDetailId"].unique()}

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i

    addr = df["address"].fillna("").str.upper().str.replace(r"[^A-Z0-9]", "", regex=True)
    keys = [df[["bank", "propertyUniqueId"]].astype(str).agg("|".join, axis=1).where(df["propertyUniqueId"].notna()),
            (df["bank"] + "|" + df["pincode"].astype(str) + "|" + addr).where(addr.str.len() > 40)]
    for key in keys:
        groups = df.assign(k=key).dropna(subset=["k"]).groupby("k")["propertyDetailId"].unique()
        for ids in groups[groups.str.len() > 1]:
            for a in ids[1:]:
                ra, rb = find(a), find(ids[0])
                pa, pb = price.get(a), price.get(ids[0])
                similar = pa and pb and 0.6 <= pa / pb <= 1.6   # same asset => similar reserve
                if ra != rb and similar and not (days.get(ra, set()) & days.get(rb, set())):
                    lo, hi = min(ra, rb), max(ra, rb)
                    parent[hi] = lo
                    days[lo] = days.get(lo, set()) | days.pop(hi, set())
    root = df["propertyDetailId"].map(find)
    return df.groupby(root)["propertyDetailId"].transform("max")


def rounds(df, asof):
    """Held (non-cancelled) rounds, ordered per property, with the previous round's reserve."""
    r = df[df["auctionStatus"] == 1].sort_values(["pid", "date"]).copy()
    g = r.groupby("pid")
    r["n"] = g.cumcount() + 1
    r["prev_reserve"] = g["reservePrice"].shift()
    r["next_date"] = g["date"].shift(-1)
    r["held"] = r["date"] < asof
    r["relisted"] = r["next_date"].notna()
    r["chg"] = r["reservePrice"] / r["prev_reserve"] - 1
    return r


def per_property(r, asof):
    import pandas as pd
    g = r.groupby("pid")
    p = g.agg(rounds=("auctionId", "size"), first=("date", "min"), last=("date", "max"),
              first_reserve=("reservePrice", "first"), last_reserve=("reservePrice", "last"),
              bank=("bank", "first"), state=("stateName", "first"), district=("districtName", "first"),
              city=("cityName", "first"), pincode=("pincode", "first"), locality=("locality", "first"),
              ptype=("propertyType", "first"), subtype=("propertySubType", "first"),
              possession=("propertyPossessionType", "last"), action=("typeOfAction", "first"),
              heading=("propertyHeading", "last"), address=("address", "last"),
              bank_ref=("propertyUniqueId", "first"), last_auction=("auctionId", "last"),
              notice=("notice", "last"))
    held = r[r["held"]]
    p["failed_rounds"] = held[held["relisted"]].groupby("pid").size()
    p["failed_rounds"] = p["failed_rounds"].fillna(0).astype(int)
    rel = r[r["prev_reserve"].notna()]
    p["same_price_relists"] = (rel["chg"].abs() < 0.005).groupby(rel["pid"]).sum()
    p["same_price_relists"] = p["same_price_relists"].fillna(0).astype(int)
    p["cut"] = 1 - p["last_reserve"] / p["first_reserve"]
    p["max_step_drop"] = -rel.groupby("pid")["chg"].min().clip(upper=0)
    p["max_step_drop"] = p["max_step_drop"].fillna(0)
    p["months_on_block"] = (p["last"] - p["first"]).dt.days / 30.4
    p["upcoming"] = p["last"] >= asof
    p["url"] = "https://baanknet.com/property-detail/" + p.index.astype(str)
    # Banks sometimes type the owner's name into the heading/locality; blank those cells.
    names = r"(?i)\b(?:S/O|W/O|D/O|MR|MRS|MS|SMT|SHRI|SRI|LATE)\b\.?\s"
    for c in ("heading", "locality"):
        p.loc[p[c].fillna("").str.contains(names), c] = None
    return p


def analyze(data_dir, out_dir):
    import pandas as pd
    pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
    os.makedirs(out_dir, exist_ok=True)
    df = load(data_dir)
    asof = pd.Timestamp.now(tz="Asia/Kolkata").normalize()
    r = rounds(df, asof)
    p = per_property(r, asof)
    out = {}

    # 1. Scale
    out["auction_records"] = len(df)
    out["cancelled"] = int((df["auctionStatus"] != 1).sum())
    out["held_rounds"] = int(r["held"].sum())
    out["listing_ids"] = int(df["propertyDetailId"].nunique())
    out["properties"] = len(p)
    out["reserve_value_cr_upcoming"] = round(p.loc[p["upcoming"], "last_reserve"].sum() / 1e7)
    out["first_date"] = str(df["date"].min().date()); out["last_date"] = str(df["date"].max().date())

    # 2. Failure rate: of rounds held at least 120 days ago, how many came back (= did not sell)?
    old = r[r["held"] & (r["date"] < asof - pd.Timedelta(days=120))]
    out["fail_rate_min"] = round(old["relisted"].mean(), 3)
    out["fail_rate_rounds"] = len(old)

    # 3. How banks price a re-auction
    rel = r[r["prev_reserve"].notna()]
    out["relists"] = len(rel)
    out["relist_same_price"] = round((rel["chg"].abs() < 0.005).mean(), 3)
    out["relist_cut"] = round((rel["chg"] <= -0.005).mean(), 3)
    out["relist_raised"] = round((rel["chg"] >= 0.005).mean(), 3)
    out["median_cut_when_cut"] = round(-rel.loc[rel["chg"] <= -0.005, "chg"].median(), 3)

    # 4. Distribution of rounds per property
    out["rounds_dist"] = p["rounds"].clip(upper=10).value_counts().sort_index().to_dict()
    out["props_5plus"] = int((p["rounds"] >= 5).sum()); out["props_10plus"] = int((p["rounds"] >= 10).sum())
    many = p[p["rounds"] >= 10]
    out["median_total_cut_10plus"] = round(many["cut"].median(), 3)
    out["share_10plus_cut_lt10pct"] = round((many["cut"] < 0.10).mean(), 3)

    # 5. Bank league table
    rel_b = rel.groupby("bank")
    old_b = old.groupby("bank")
    bank = pd.DataFrame({
        "properties": p.groupby("bank").size(),
        "held_rounds": r[r["held"]].groupby("bank").size(),
        "fail_rate_min": old_b["relisted"].mean(),
        "relists": rel_b.size(),
        "same_price": rel_b["chg"].apply(lambda s: (s.abs() < 0.005).mean()),
        "raised": rel_b["chg"].apply(lambda s: (s >= 0.005).mean()),
        "median_cut_when_cut": rel_b["chg"].apply(lambda s: -s[s <= -0.005].median()),
        "avg_rounds": p.groupby("bank")["rounds"].mean(),
        "props_10plus": p[p["rounds"] >= 10].groupby("bank").size(),
    }).fillna(0).sort_values("held_rounds", ascending=False)
    bank = bank[bank["held_rounds"] >= 500]
    bank.round(3).to_csv(os.path.join(out_dir, "banks.csv"))
    out["bank_table"] = bank.round(3)

    # 6. By state and by property type
    st = pd.DataFrame({"properties": p.groupby("state").size(),
                       "fail_rate_min": old.groupby("stateName")["relisted"].mean(),
                       "same_price": rel.groupby("stateName")["chg"].apply(lambda s: (s.abs() < 0.005).mean()),
                       "avg_rounds": p.groupby("state")["rounds"].mean()}).dropna()
    out["state_table"] = st[st["properties"] >= 500].sort_values("avg_rounds", ascending=False).round(3)
    ty = pd.DataFrame({"properties": p.groupby("subtype").size(),
                       "fail_rate_min": old.groupby("propertySubType")["relisted"].mean(),
                       "avg_rounds": p.groupby("subtype")["rounds"].mean(),
                       "median_cut": p.groupby("subtype")["cut"].median()})
    out["type_table"] = ty[ty["properties"] >= 300].sort_values("properties", ascending=False).round(3)
    out["possession_table"] = old.groupby("propertyPossessionType")["relisted"].agg(["mean", "size"]).round(3)
    band = pd.cut(old["reservePrice"], [0, 1e6, 2.5e6, 5e6, 1e7, 5e7, 1e12],
                  labels=["<10L", "10-25L", "25-50L", "50L-1Cr", "1-5Cr", ">5Cr"])
    out["price_band_table"] = old.groupby(band, observed=True)["relisted"].agg(["mean", "size"]).round(3)

    # 7. Does cutting the price actually sell the property?
    #    For held rounds (old enough to know the outcome), compare the chance the property
    #    comes back after a round that cut the price vs one that repeated the price.
    o2 = old[old["prev_reserve"].notna()].copy()
    o2["move"] = pd.cut(o2["chg"], [-1, -0.15, -0.005, 0.005, 10],
                        labels=["cut>15%", "cut 0.5-15%", "same", "raised"])
    out["sell_vs_move"] = o2.groupby("move", observed=True)["relisted"].agg(["mean", "size"]).round(3)

    # 8. Zombies: auctioned 10+ times, price cut < 10% overall
    zombies = p[(p["rounds"] >= 10) & (p["cut"] < 0.10)].sort_values("rounds", ascending=False)
    out["zombies"] = len(zombies)
    out["zombie_value_cr"] = round(zombies["last_reserve"].sum() / 1e7)
    cols = ["rounds", "first", "last", "first_reserve", "last_reserve", "cut", "max_step_drop", "same_price_relists",
            "bank", "state", "district", "subtype", "possession", "heading", "url"]
    zombies[cols].to_csv(os.path.join(out_dir, "zombies.csv"))

    # 9. Motivated sellers: upcoming auction, 4+ failed rounds, reserve cut 30%+ from the
    #    bank's own first reserve (itself set from a registered valuer's report).
    #    A single step down of more than 35% is usually a typo or a re-scoped lot, not a real
    #    discount, so those are left out; so is machinery (movable property).
    movable = p["heading"].fillna("").str.contains(r"(?i)machin|harvester|vehicle|tractor|truck|\bcar\b|suv|mercedes|bus\b")
    deals = p[p["upcoming"] & (p["rounds"] >= 5) & (p["cut"] >= 0.30) & (p["possession"] == "Physical")
              & (p["max_step_drop"] <= 0.35) & ~movable]
    deals = deals.sort_values("cut", ascending=False)
    deals[cols].to_csv(os.path.join(out_dir, "deals.csv"))  # no addresses: they can name people
    out["deals"] = len(deals)
    out["deals_by_type"] = deals["ptype"].value_counts().to_dict()
    out["deals_value_cr"] = round(deals["last_reserve"].sum() / 1e7)

    # 10. Decimal slips: a round whose reserve is ~10x off both neighbours (e.g. Rs 56.8 lakh
    #     entered for a Rs 5.68 crore asset), i.e. a typo that went live on the portal.
    g = r.groupby("pid")["reservePrice"]
    nxt = g.shift(-1)
    ratio_prev, ratio_next = r["reservePrice"] / r["prev_reserve"], r["reservePrice"] / nxt
    slip = (((ratio_prev - 0.1).abs() < 0.02) & ((ratio_next - 0.1).abs() < 0.02)) | \
           (((ratio_prev - 10).abs() < 0.2) & ((ratio_next - 10).abs() < 0.2))
    slips = r[slip].assign(prev=r["prev_reserve"], next=nxt)
    slips[["pid", "auctionId", "date", "prev", "reservePrice", "next", "bank", "stateName",
           "propertySubType"]].to_csv(os.path.join(out_dir, "decimal_slips.csv"), index=False)
    out["decimal_slips"] = len(slips)
    out["decimal_slips_low"] = int((slips["reservePrice"] < slips["prev"]).sum())

    # 11. What happened to properties whose last round is 4+ months old? If they are still in
    #     the live listings they are unsold and parked; if gone, they were sold or withdrawn.
    live_path = os.path.join(data_dir, "properties.jsonl")
    if os.path.exists(live_path):
        live = set(pd.read_json(live_path, lines=True)["propertyDetailId"])
        ids = df.groupby("pid")["propertyDetailId"].apply(set)
        p["still_listed"] = [bool(ids[i] & live) for i in p.index]
        out["live_listings"] = len(live)
        stale = p[p["last"] < asof - pd.Timedelta(days=120)]
        out["stale_props"] = len(stale)
        out["stale_still_listed"] = round(stale["still_listed"].mean(), 3)
        gone = stale[~stale["still_listed"]]
        out["gone_by_rounds"] = gone["rounds"].clip(upper=10).value_counts(normalize=True).sort_index().round(3).to_dict()
        out["gone_median_cut"] = round(gone["cut"].median(), 3)
        parked = stale[stale["still_listed"] & (stale["rounds"] >= 2)]  # failed, still listed, idle 4+ months
        out["parked_no_auction"] = len(parked)
        out["parked_value_cr"] = round(parked["last_reserve"].sum() / 1e7)
        # Upcoming-auction properties: share that have already failed before
        up = p[p["upcoming"]]
        out["upcoming_props"] = len(up)
        out["upcoming_already_failed"] = round((up["rounds"] >= 2).mean(), 3)
        out["upcoming_failed_5plus"] = round((up["rounds"] >= 6).mean(), 3)

    p.drop(columns=["address"]).to_csv(os.path.join(out_dir, "properties_summary.csv.gz"))
    for k, v in out.items():
        print(f"\n## {k}\n{v}")
    return out, p, r


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "fetch":
        fetch(sys.argv[2])
    elif cmd == "props":
        props(sys.argv[2])
    elif cmd == "history":
        history(sys.argv[2])
    elif cmd == "notices":
        notices(sys.argv[2], sys.argv[3])
    elif cmd == "analyze":
        analyze(sys.argv[2], sys.argv[3])
