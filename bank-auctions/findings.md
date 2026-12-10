# India's bank-auction loop: what 395,000 BAANKNET auction records show

*Data pulled 10 Dec 2026 from [BAANKNET](https://baanknet.com), the e-auction portal that all public-sector banks use to sell property seized from defaulters (SARFAESI / DRT). Code: [`baanknet.py`](baanknet.py). Outputs: [`out/`](out/).*

## Idea picked, and why

From the PDF I picked **#1, the bank-auction property finder**. Of the shortlisted ideas it was the only one whose data was fully reachable:

- **CDSCO** drug alerts, **eCourts** and **ITAT** were blocked or behind captchas from here.
- **Insurance ombudsman** awards are no longer published.
- **BAANKNET** has an open listing API (robots.txt allows everything) that returns **every auction round since July 2024**, with reserve price, bank, location and the scanned sale notice.

The portal itself only shows the *current* auction. Stitching the rounds together per property gives a history the portal doesn't show. A couple of listing sites now show the previous round for each listing (BankAuctionDeals, eAuctionsNews), but none publishes failure rates, same-price relists or bank-by-bank behaviour. See the [landscape report](../reports/Indian%20bank%20auction%20tools%20landscape.md).

## Headline discovery

**Public-sector banks are stuck in an auction loop. At least 3 of every 4 auction rounds fail. In 57% of re-auctions the bank offers the property again at exactly the price that just failed, even though repeating a price works no better than a small cut.**

- **7,722 properties have gone under the hammer 10 or more times.** One 208 sq ft flat in Virar has been auctioned **28 times in 28 months**, 25 of them at an unchanged price.
- **₹10,101 crore** of property is scheduled for auction right now. **80% of it has already failed at least once, and 44% has failed five or more times.**
- Official figures give no failure rate. The Sept 2026 numbers say "more than 87,000 property auctions" and "₹72,000 crore auctioned" since July 2024 ([Angel One, citing ET, 9 Sep 2026](https://www.angelone.in/news/economy/banks-eyes-to-e-auction-vehicles-on-baanknet-to-accelerate-recoveries)). By that date the portal had actually held **331,112 rounds for 100,789 distinct properties**.
- The scale of failure has been reported once before. A June 2026 Mint report (syndicated by Hindustan Times) said only 26,493 of 272,208 BAANKNET auctions between Jul 2024 and Apr 2026 drew any bid, so over 90% got none ([HT via PressReader](https://www.pressreader.com/india/hindustan-times-ranchi/20260625/281758456006911)). That fits our ≥75.7%, which is a floor. The official "14.74% success rate" counts out-of-auction settlements as successes. What is new here is the property-level loop: same-price relists, what happens after each pricing decision, the bank table and the parked stock.

## Best findings

### 1. At least 75.7% of auction rounds fail
- Of 318,709 rounds held more than four months ago, 75.7% were followed by another auction of the same property, so they did not sell.
- This is a **lower bound**: relists the code couldn't link, or that moved off the portal, count as "sold".
- The failure rate is the same everywhere:

  | Cut | Range |
  |---|---|
  | Physical vs symbolic possession | 75.7% vs 75.9% |
  | Price band (<₹10L up to >₹5 crore) | 71–77% |
  | Property type (flats, houses, plots, shops, factories, farmland) | 64–81% |
  | Every large state | 60–81% |

  So the problem is how the auctions are run, not that the assets are bad.

### 2. Banks re-run failed auctions at the same price, and it doesn't work
Of 268,878 re-auctions:

| What the bank did after a failed round | Share | Chance the next round also fails |
|---|---|---|
| Same reserve price | **57.4%** | **82.2%** |
| Cut of 0.5–15% (46% of all cuts are exactly 10%) | 33.8% | 79.4% |
| Cut of more than 15% | 3.1% | **68.2%** |
| *Raised* the price | 5.7% | 82.7% |

- The pattern holds **within every bank**. For example, SBI rounds after a >15% cut fail 51% of the time versus 69% after a repeated price; at Bank of Baroda it's 58% vs 70%.
- **A token cut is as useless as no cut. Only deep cuts move the needle, and banks almost never make them.**
- For context, courts have upheld phased 10% cuts after failed auctions ([LiveLaw on a Telangana HC ruling](https://www.livelawbiz.com/ibc/high-court/telangana-high-court-upholds-reserve-price-reduction-after-repeated-failed-sarfaesi-auctions-523176)). The 10% step looks like convention, not a rule.

### 3. Some banks are far worse than others ([`out/banks.csv`](out/banks.csv))

| Bank | Properties | Rounds held | Rounds that failed | Relists at same price | Properties auctioned 10+ times |
|---|---|---|---|---|---|
| **Canara Bank** | 21,838 | 110,448 | **84%** | 54% | **3,830 (17.5%)** |
| Punjab National Bank | 15,363 | 62,172 | 82% | 62% | 1,319 |
| Union Bank of India | 12,309 | 52,841 | 81% | 64% | 1,321 |
| Bank of India | 7,669 | 25,506 | 74% | **77%** | 422 |
| Punjab & Sind Bank | 1,884 | 4,710 | 67% | **78%** | 35 |
| Bank of Baroda | 11,206 | 24,798 | 60% | 46% | 158 |
| State Bank of India | 11,876 | 23,858 | 55% | 55% | 114 |
| Indian Bank | 8,602 | 16,807 | 54% | 48% | 40 |
| Indian Overseas Bank | 3,361 | 9,654 | 69% | **26%** | 85 |

- Canara Bank alone runs **30% of all auction rounds on the portal**. When it does cut, its median cut is only 5.5% (other banks: 10%).
- Indian Overseas Bank and IDBI rarely repeat a failed price.

### 4. "Zombie" assets: 2,078 properties auctioned 10+ times with less than 10% total price cut (₹1,322 crore)
Full list: [`out/zombies.csv`](out/zombies.csv). Examples (check any of them live with `python baanknet.py history <id>`):

- **Flat in Virar East, Central Bank of India** ([172367](https://baanknet.com/property-detail/172367)). 28 auctions, Aug 2024 – Dec 2026. Reserve went from ₹8.32L to ₹7.2L, with 25 relists at the same price.
- **Granite-quarry land, Kollegal, Canara Bank** ([244460](https://baanknet.com/property-detail/244460)). 14 auctions with the reserve stuck at about **₹109 crore** (±1%). The [sale notice](https://cdn.baanknet.com/Production/Application-Documents/Generic-Instance/Auction/Auctioneer/auction-document/44/398430/529353.pdf) shows the bank is recovering **₹1.44 crore**. The earnest-money deposit alone (₹10.9 crore) is 7.6× the debt.
- **Hospital building, Ballari, Union Bank of India** ([257436](https://baanknet.com/property-detail/257436)). 15 auctions at ₹5.68 crore. One 10% cut was reversed at the next round, and one round was published at ₹56.8 lakh (see #6).
- **Plant in TSIIC Biotech Park, Siddipet, Canara Bank** ([252584](https://baanknet.com/property-detail/252584)). 14 auctions, ₹46.8 crore → ₹44.2 crore.

### 5. Inventory that is quietly parked
- **17,714 properties (₹16,349 crore reserve)** failed at least once, are still listed, and have had no auction in 4+ months.
- Of properties whose last round was 4+ months ago, 57% have left the portal (sold, settled or withdrawn).
- 45% of those that left did so after a single round, at the original price. The market clears quickly or not at all.

### 6. Data-quality failures on a live government portal
- **148 rounds were published with a reserve price off by exactly 10×** and corrected the next round. 118 were too low; **Canara Bank accounts for 78**. Examples:
  - A ₹14.85 crore Canara asset in Kerala listed at ₹1.35 crore ([252379](https://baanknet.com/property-detail/252379), auction 226166, Dec 2025).
  - The Ballari hospital listed at ₹56.8 lakh instead of ₹5.68 crore (auction 349563, Aug 2026).
  - A Punjab & Sind Bank godown listed at ₹28.5 crore instead of ₹2.85 crore ([245510](https://baanknet.com/property-detail/245510)).
- A too-low reserve invites a legal fight if anyone bids. A too-high one guarantees another failed round. List: [`out/decimal_slips.csv`](out/decimal_slips.csv).

### 7. A typical reserve covers only two-thirds of the debt
- I OCR'd the scanned sale notices of 400 randomly chosen auctions and read the outstanding dues in 190 of them ([`out/notice_sample.csv`](out/notice_sample.csv)).
- **Median reserve / dues = 0.67** (quartiles 0.33–1.27). So even a sale at full reserve usually leaves the bank short. That plausibly explains why branches avoid cuts: each cut is a visible, booked loss.
- About 1 in 10 auctions has a reserve above 2.5× the debt (Kollegal is the extreme case). There the surplus goes to the borrower, so a cut would cost the bank nothing.

### 8. Motivated sellers: 245 properties with a steady discount ladder ([`out/deals.csv`](out/deals.csv))
Filter: an auction scheduled now, 5+ rounds, physical possession, reserve down 30%+ from the bank's own first reserve, and no single step above 35% (which screens out typos and re-scoped lots). Total ₹115 crore; 182 residential. Examples, all with auctions in the next three weeks:

| Property (id) | Bank | Rounds | First reserve → now |
|---|---|---|---|
| Industrial land + factory, Kolar (formerly Scotts Garments Ltd, in liquidation) ([218194](https://baanknet.com/property-detail/218194)) | Canara | 17 | ₹24.9 cr → **₹10.25 cr** |
| Eight godowns (J-206 to J-213), Kalher, Bhiwandi, physical possession, "encumbrances: nil" ([203313](https://baanknet.com/property-detail/203313)) | Union | 16 | ₹3.10 cr → **₹1.21 cr** |
| 581 m² bungalow plot, Waghodia, Vadodara ([219963](https://baanknet.com/property-detail/219963)) | Canara | 23 | ₹67.7L → **₹33.2L** |
| Flat, Nallasopara East ([229175](https://baanknet.com/property-detail/229175)) | Canara | 16 | ₹19.6L → **₹7.5L** |
| Office, Mangrani Complex, Kalupur, Ahmedabad ([171268](https://baanknet.com/property-detail/171268)) | BoB | 16 | ₹26.8L → **₹9.25L** |

- Notice OCR flags real pending cases on two shortlisted lots: **SA 129/2025 at DRT-2 Ahmedabad** on a Bank of Baroda factory in Amreli ([283917](https://baanknet.com/property-detail/283917)), and **SA 429/2023 at DRT Jaipur** on an Indian Bank lot in Dausa ([71826](https://baanknet.com/property-detail/71826)).
- This is the "auction + litigation" combined signal from the PDF, and it can be read straight out of the notices.
- The "cut" is measured against the bank's own first reserve on BAANKNET, not against market value. Every deal needs a site visit and a title check.

## Why it matters and what we can do with it

1. **Act on it ourselves, or sell it to buyers.**
   - Re-auction prices are predictable: after a failed round the price either stays put (57%) or drops 10% (most cuts). Rounds come every ~39 days (median) and three in four fail, so a patient bidder can usually wait a round at no risk.
   - A simple product would show what BAANKNET hides: each property's full auction history, the expected next reserve, and the chance this round fails, plus notice-extracted dues and litigation status.
   - The obvious first customers are investors and brokers who already use bank auctions.
   - Competition: BankAuctionDeals already sells previous-round comparison, relist alerts and tribunal (DRT) checks for ₹2,500 a quarter. Its public index shows a 10.0% median cut, matching our 9.9%. Retail listings alone are a crowded, cheap market.
2. **A story worth publishing.**
   - The angle is the "auction loop": 57% repeat-price relists, the 28-round Virar flat, ₹109 crore reserve for a ₹1.44 crore debt, 10× typos, and the bank league table.
   - None of this contradicts the official numbers. It is what they leave out.
   - Natural outlets: ET, Business Standard, Mint, The Ken.
3. **Sell it to the banks.**
   - Canara, PNB and Union Bank burn most rounds. A pricing tool ("this lot needs a >15% cut, or a fresh valuation, to have a real chance") and an alert for 10× typos would save each bank thousands of wasted auctions, newspaper notices and inspection days a year.
   - Buyers here: PSB Alliance (which runs BAANKNET), bank recovery heads, and the Department of Financial Services.
4. **Distressed-asset funds and ARCs.** The zombie list (₹1,322 crore) and the parked list (₹16,349 crore) are ready-made portfolios for bulk-purchase offers. This is the weakest route: the landscape research found no fund that buys bank-auction properties in bulk. Funds and ARCs buy loan books instead.

## What I'd do next

1. **Test with buyers (the PDF's step 2).** Send `out/deals.csv` (filter to one city) to five bank-auction investors or brokers in Mumbai, Ahmedabad and Bengaluru, and ask what a weekly feed with history and notice checks is worth.
2. **Pitch the story.** Lead with findings 1, 2, 4 and 6 and the bank table. Ask PSB Alliance for comment and for its official success rate. Alternatively, file an RTI with DFS asking for successful vs total auctions on BAANKNET by bank.
3. **Close the main gap: sold vs withdrawn.**
   - Re-pull listings weekly. A property that drops out right after a round, with no further auction, was very likely sold.
   - For a sample, confirm with the branch, or check the sub-registrar or encumbrance records.
4. **OCR every notice for upcoming auctions** (~7,800; about 6 hours on 4 cores with the existing `notices` command). Add dues, possession date and litigation flags to every live lot, then cross-check the top deals against DRT and eCourts case status.
5. **Automate.** A weekly `fetch` → `analyze` run keeps it fresh. A full pull takes about an hour: roughly 5,000 API calls of 100 records each, across 133 queries.

## Method and caveats

- **Data:** 394,537 auction records (98.5% of all auction IDs issued, 9 Jul 2024 – Dec 2026), of which 370,040 are held rounds and 16,665 cancelled. They cover 121,456 listings, which collapse to 108,994 properties once relisted copies are linked. A live-listings snapshot holds 72,745 properties.
- **Linking relists:** a few banks relist a property under a new listing ID. I treat two listings as one property only when all of these hold:
  - same bank;
  - same bank property reference, or same full address and PIN code;
  - never auctioned on the same day;
  - reserve prices within 0.6–1.6× of each other.
- **"Failed" means the property was auctioned again later.** A re-auction after a winning bidder defaulted would also count; that is rare. Properties relisted off the portal or under unlinked IDs count as successes, so the failure rate is a floor.
- **Reserve-price cuts are measured against the first BAANKNET reserve.** Properties auctioned before July 2024 (on the old e-Bikray/IBAPI portals) may already have been cut.
- **SBI's and Indian Bank's lower failure rates** may partly reflect relisting patterns the linker misses.
- **The OCR dues sample is small (190).** Multi-property loans inflate dues relative to a single lot's reserve.
- **Privacy:** following the DPDP note in the PDF, borrower names, addresses and OCR snippets are not saved in `out/`. The raw pull stays outside the repo.

## Reproduce

```bash
pip install requests pandas   # notices also needs poppler-utils and tesseract-ocr
```
```bash
python baanknet.py fetch DATA && python baanknet.py props DATA && python baanknet.py analyze DATA out
```
```bash
python baanknet.py notices DATA out
```
```bash
python baanknet.py history 172367
```

Any auction history can also be checked directly against the public API:

```bash
curl -s -X POST https://baanknet.com/api/v1/auction/detail/auction-listing -H 'Content-Type: application/json' --data '{"auctionStatus":"all","limit":100,"page":1,"search":{"propertyDetailId":172367}}'
```
