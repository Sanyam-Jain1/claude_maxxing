# Indian legal data, litigation checks and property title/due-diligence tools for vetting bank-auction properties and defaulting borrowers

Research date: 10 December 2026. Prices are as displayed on vendor or official pages when accessed in December 2026 unless another date is given. "PAYG" means pay as you go. Most vendor claims come from the vendors' own marketing pages and have not been independently verified.

---

## 1. Court and tribunal data: official portals, legal databases and litigation-check APIs (access method and pricing)

### Takeaway
No official machine-readable API exists for eCourts, the DRT portal or NCLT. The official portals are free but go one case at a time, need a captcha, and their terms say they are "for reference only". The working data layer is commercial:
- **Per-call APIs:** Indian Kanoon charges ₹0.02–0.50 per call. eCourtsIndia charges ₹0.05–3.75 per call, plus ₹33–99 for an AI "Legal Check".
- **Enterprise litigation-check vendors:** Perfios/Karza Litigation BI, Legitquest LIBIL, Probe42, Attestr, Gridlines, AuthBridge, Surepass and Signzy. Almost none publish per-check prices; most are quote-based.

### Cited Findings

**Official court portals (eCourts / NJDG / High Courts)**
- A third-party SDK author says eCourts holds millions of case records across 25+ High Courts, 700+ District Courts and the Supreme Court, "but there's no official API". This is one developer's statement, not an eCourts statement — [bharat-courts on PyPI](https://pypi.org/project/bharat-courts/)
- A GitHub scraper project says the official site needs CAPTCHA for every case search and download. Its author treats automated CAPTCHA solving as off-limits and points to the official eCourts mobile app as a more automatable route — [GitHub CourtScraper](https://github.com/mkp151203/CourtScraper)
- eCourts party-name search accepts a partial (minimum 3 characters) or full party name, and can fall back to advocate-name search — [TaxGuru eCourts guide](https://taxguru.in/corporate-law/check-district-sessions-court-case-status-online-india-complete-ecourts-guide.html)
- Party-name search is less reliable than searching by CNR or case number. Common names return many hits, so filtering by year or court helps — [casestatus.in guide](https://casestatus.in/guides/how-to-find-your-case/)
- The eCourts High Court services terms (last updated 14 Oct 2016) say:
  - documents are "for reference purposes only" and "should not be construed as a statement of law or used for any legal purposes";
  - "users are advised to verify / check with the authorities concerned";
  - "Under no circumstances will e-Committee be liable for any expense, loss or damage."

  The page says nothing on scraping or automated access — [hcservices.ecourts.gov.in terms](https://hcservices.ecourts.gov.in/hcservices/static/terms.php)
- The Delhi High Court has a separate "party name wise status" search — [Delhi HC](https://delhihighcourt.nic.in/app/party-name-wise-status)

**Bulk and open datasets (unofficial)**
- The vanga/indian-high-court-judgments project publishes High Court judgments on a public AWS S3 bucket that needs no AWS credentials. Its README says most of the corpus was scraped from the eCourts website and asks users to scrape responsibly — [README](https://raw.githubusercontent.com/vanga/indian-high-court-judgments/main/README.md)
- The bharat-courts package reads the Dattam Labs AWS Open Data buckets: Supreme Court judgments from 1950 onward and 25 High Courts — [PyPI](https://pypi.org/project/bharat-courts/)
- Apify has paid scraping "actors" for eCourts case status by CNR and by party. At least one uses a third-party CAPTCHA-solving service — [Apify eCourts Case Scraper](https://apify.com/codingfrontend/ecourts-case-scraper); [Apify parseforge CNR scraper](https://apify.com/parseforge/court-records-ecourt-india-scraper)
- On a DataMeet thread, a CivicDataLab contributor said getting eCourts data is "definitely possible". Another commenter warned the court institution could shut the portal or block scraping — [DataMeet Google Group](https://groups.google.com/g/datameet/c/n5Eg_LmyV1A/m/lQH6HFiCAAAJ)

**DRT / DRAT**
- A Lok Sabha answer describes e-DRT:
  - online case status "right from filing of a case till it gets disposed";
  - searchable by case number, petitioner name, respondent name and advocate name;
  - online filing for applicants and advocates.

  — [Lok Sabha answer (eparlib)](https://eparlib.nic.in/bitstream/123456789/666820/1/20949.pdf)
- The e-DRT user manual (2024) says filing starts at drt.gov.in under "Login External", with a "DRT Selection and Case Details Search" step — [DRT user manual (SlideShare)](https://www.slideshare.net/slideshow/drt-user-manual-online-filing-2322024/266452568)
- Access check, 10 Dec 2026: drt.gov.in returned only the text "DRATS" to an automated fetch, and cis.drt.gov.in returned HTTP 503. The portal could not be machine-read during this research — [drt.gov.in](https://drt.gov.in/); [cis.drt.gov.in](https://cis.drt.gov.in/)

**NCLT / IBBI**
- NCLT's site has:
  - a case-number search with fields for filing number, case number, party name and advocate;
  - order searches by party, date, bench and judge.

  It warns that "case wise search is on the Free Text basis where the information may not be accurate". Cases filed before 31 Aug 2021 need a separate data page — [NCLT case-number search](https://nclt.gov.in/case-number-wise-search); [NCLT order party-wise](https://nclt.gov.in/order-party-wise)
- IBBI runs a searchable orders database. A search returned 39,978 results across "Orders – NCLT" and "Orders – IBBI". IBBI warns that its posted orders are not certified copies — [IBBI orders search](https://ibbi.gov.in/search/index/orders)
- NCLAT case status, judgments and daily orders are on the NCLAT e-filing portal — [NCLAT notice](https://nclat.nic.in/flash-news/users-may-access-case-status-judgments-and-daily-orders-through-nclat-e-filing-portal)

**Indian Kanoon (judgment search and API)**
- Official API pricing (INR per request):
  - Search: ₹0.50
  - Document: ₹0.20
  - Document fragment: ₹0.05
  - Document metainfo: ₹0.02

  New sign-ups get ₹500 of free credit. Verified non-commercial use cases get ₹10,000 of free credit every month. No separate commercial tier is shown — [Indian Kanoon pricing](https://indiankanoon.org/members/pricing); [API site](https://api.indiankanoon.org/)
- A Delhi HC single judge (Justice Sachin Datta, 29 May, per LiveLaw) recognised a right to be forgotten under Article 21. Search engines and legal databases, Indian Kanoon included, were directed to de-index and disable name-based search for the judgments named in the petitions. Indian Kanoon appealed:
  - the Division Bench (Justice C. Hari Shankar) issued notice and listed the case for 2 Sept (LiveLaw, 19 Aug 2026);
  - the Bench said the appeals raise "serious accessibility issues".

  — [LiveLaw 19 Aug 2026](https://www.livelaw.in/high-court/delhi-high-court/indian-kanoon-right-to-be-forgotten-name-based-search-546426); [LiveLaw on appeal](https://www.livelaw.in/high-court/delhi-high-court/indian-kanoon-challenge-disable-name-based-search-of-court-records-right-to-be-forgotten-541108)
- The Supreme Court has separately stayed a Madras HC direction to remove an acquittal judgment from Indian Kanoon — [SC Observer](https://www.scobserver.in/journal/when-a-name-becomes-a-sentence/)

**eCourtsIndia.com (private, "a non Govt. Initiative")**
- Plans (ex-18% GST):
  - **PAYG:** from ₹1,000 for 1,000 credits; calls cost 3× the base rate; credits never expire.
  - **Enterprise Monthly:** ₹10,000/month for 10,000 credits at base rate.
  - **Enterprise Annual:** ₹1,00,000 for 1,20,000 credits.
  - **Free:** ₹200 on signup.

  Per-call prices, base / PAYG:

  | Endpoint | Base | PAYG |
  |---|---|---|
  | Case Search | ₹0.20 | ₹0.60 |
  | Case Detail by CNR | ₹0.50 | ₹1.50 |
  | Case Refresh | ₹0.05 | ₹0.15 |
  | Order PDF | ₹1.25 | ₹3.75 |
  | Order + AI summary | ₹2.50 | ₹7.50 |
  | "Legal Check" (AI report) | ₹33 | ₹99 |
  | FIR PDF | ₹1.50 | ₹5.00 |

  Claimed coverage is "All court types: District, High, Supreme, Tribunals, Consumer". DRT and NCLT are not named — [eCourtsIndia pricing](https://ecourtsindia.com/api/pricing)
- eCourtsIndia claims 26+ crore indexed records. Its own blog says 26.8 crore. A DEV article says 27.9 crore — [eCourtsIndia blog](https://blogs.ecourtsindia.com/2026/04/17/three-legaltech-whitespace-plays-2026-27/); [DEV Community](https://dev.to/rchtjn2/how-to-use-the-ecourtsindia-api-search-279-crore-indian-court-records-56p7)

**Legal research databases (subscription, not built for per-borrower checks)**
- Manupatra official plan PDFs (ex-tax):
  - Starter ₹14,250 (offered only for 2 years; state selection applies, per a third-party listing)
  - Core ₹25,700
  - Saver ₹24,700 (7 pm–7 am access)

  — [Manupatra Starter](https://www.manupatra.ai/subscription-plans/starter-plan.pdf); [Core](https://www.manupatra.ai/subscription-plans/core-plan.pdf); [Saver](https://www.manupatra.ai/subscription-plans/saver-plan.pdf)
- SCC Online: no official individual price found. Third-party estimates conflict: ₹12,000–15,000 a year versus about ₹40,000 a year. AI Pro is sold as an add-on to the Web Edition — [SCC Online AI Pro](https://www.scconline.com/ai-pro); [bharat.law comparison (competitor page)](https://bharat.law/resources/bharat-law-vs-scc-online-2026)
- CaseMine: a competitor page says the "AI Premium" plan is $1,499.99 a year. Not verified with CaseMine — [bharat.law comparison](https://bharat.law/resources/bharat-law-vs-scc-online-2026)

**Litigation-check APIs used by lenders, fintechs and background-verification firms**
- **Perfios / Karza "Litigation BI"** (article dated 12 Dec 2022):
  - covers "over 3500 courts" from 750 sources: Supreme Court, High Courts, District Courts, Consumer Courts, CCI, SAT, NGT, ITAT, CESTAT, **DRT, NCLT**, ATFP, RERA and NCLAT;
  - fuzzy and phonetic name matching, with filters for DIN, CIN, address and vehicle number;
  - data updated daily, with email alerts.

  No pricing is published — [Perfios](https://perfios.ai/?p=15011)
- Perfios acquired Karza in 2022. Karza's suite bundles adverse court records with bureau, GST and MCA data — [productgrowth.in review](https://productgrowth.in/tools/kyc-identity/karza/)
- **Legitquest LIBIL / Litigation Check:**
  - claims "500M+ Indian legal records": SC, all HCs, district courts, major tribunals, orders and FIRs;
  - "AI-based identity resolution" for matching;
  - available via API, subscription or pay per use;
  - Detailed reports in 2–4 hours; lawyer-verified reports in 3–5 business days;
  - client logos include CSB Bank and Axis Capital.

  No per-check price is given — [Legitquest Litigation Check](https://www.legitquest.com/product/litigation-check)
- **Probe42:**
  - its "Financial Dispute" data covers 64,880+ litigation cases across 16,057 corporates, drawn from 700+ courts and tribunals;
  - it also tracks open charges (secured borrowings).

  Pricing is on request — [Probe42 insights](https://resources.probe42.in/probe-perspectives/business-intelligence/financial-dispute-trends-india-2025/); [Probe42 business](https://probe42.in/business.html)
- **Tofler** plans (undated vendor page): Pro ₹15,000 + GST, Growth ₹28,000 + GST, Enterprise ₹1.5 lakh + GST. Litigation reports appear only in the Enterprise tier — [Tofler](https://get.tofler.in/)
- **Attestr:** a Court Record Check API covering the Supreme Court, High Courts, sessions and magistrate courts, district civil courts and tribunals. It is asynchronous (you poll for results) — [Attestr docs](https://attestr.developerhub.io/attestr-docs/court-record-check-api)
- **Gridlines (OnGrid):** a Criminal & Court Record Verification (CCRV) API pitched at NBFCs and fintechs to cut NPA risk — [CXOToday](https://cxotoday.com/press-release/gridlines-by-ongrid-looks-at-transforming-underwriting-in-lending-launches-indias-pioneering-criminal-and-court-record-verification-ccrv-api/)
- **AuthBridge:** a court database covering "over 5000 district courts, High Courts, and the Supreme Court across 36 states and UTs", updated every two weeks — [AuthBridge](https://authbridge.com/?p=37420)
- **Surepass** (eCourts / CNR / court-record APIs) and **Signzy** ("Individual Court Case Check – Search": name required, address optional) publish no prices; both are quote-based — [Surepass eCourts API](https://surepass.io/ecourts-api/); [Signzy docs](https://docs.signzy.com/api-marketplace/individual-court-case-check-search) (the Signzy docs URL returned 404 on fetch, 10 Dec 2026)
- **Legalkart** lists ₹1–2 per hit for some court display-board APIs — [Legalkart API services](https://www.legalkart.com/api-services)
- **Lender practice:**
  - Court records rarely carry PAN or DIN, so lenders confirm a name hit with at least two extra data points, such as father's name, address or company.
  - A pre-sanction check covers district courts, HCs, NCLT, DRTs, IBBI announcements and wilful-defaulter lists.

  — [Digiqt blog](https://digiqt.com/blog/litigation-check-on-borrowers/)

### Inferences
- For a data product, the cheapest compliant-looking route is to license from Indian Kanoon (judgments) and eCourtsIndia (case status and orders). Neither shows a published redistribution licence, so resale rights need negotiation.
  - At eCourtsIndia enterprise rates, one party-name search plus three case-detail pulls costs about ₹1.70 ex-GST.
  - One "Legal Check" costs ₹33–99.
- DRT coverage is the weakest link:
  - Only Perfios/Karza explicitly lists DRT and NCLT.
  - eCourtsIndia's coverage claim does not name DRT.
  - The official DRT portal was unreachable to automated fetches.
  - DRT data is the most important source for auction properties, because SARFAESI challenges go there as Section 17 securitisation applications (S.A.) and appeals go to DRAT.
- Name-based matching without PAN, CIN or DIN makes false positives and negatives a core product risk. Vendors stress fuzzy or AI identity resolution for this reason.

### Gaps
- No official eCourts, NJDG or DRT API or bulk-access programme was found. I could not confirm whether NJDG offers API access to departments or institutions.
- Not found: Jupitice, "Lawyered", CRIF commercial reports, Experian commercial litigation flags, Karza/Perfios per-check price, Probe42 price, Signzy and Surepass prices.
- Leegality appears to be an e-sign/e-stamp vendor, not a litigation-data vendor. I found no evidence of a litigation product.
- The exact search fields and captcha on cis.drt.gov.in could not be verified (HTTP 503).
- Tracxn funding data for legal-data vendors was not retrieved.

---

## 2. Property title and encumbrance: state registration portals, CERSAI and proptech/legal-service vendors

### Takeaway
Title verification in India is state by state, across registration and land-record portals of varying depth. Maharashtra offers a free Index II search from 1985 (paid title searches were repriced in Aug 2026). Telangana moved to Bhu Bharati in 2025. CERSAI public search costs about ₹10 + GST per search, by asset or by debtor. Private vendors fall into two groups:
- **Document fetchers:** Landeed (VC-backed).
- **Lawyer-led title-opinion services:** NoBroker at ₹14,999–17,999; Vault Proptech at ₹9,999.

Transaction-data platforms such as Zapkey/Propstack and Square Yards sell registration records, not title opinions.

### Cited Findings

**State portals**
- **Maharashtra IGR:**
  - "Free Search to view Index II for all registered documents (1985 onwards)" on the Free eSearch Portal;
  - "Paid Search to conduct title search along with copy of document since 1985" on the Paid eSearch Portal.

  — [IGR Maharashtra ease-of-doing-business page](https://igrmaharashtra.gov.in/Home/ease_of_doing_business)
- Secondary guides say the free search works by year and property number, not owner name. Older paid-search figures conflict: ₹25 per property per year with a ₹300 minimum wallet, versus ₹20 per year per document — [Housing.com IGR guide](https://housing.com/news/igr-maharashtra); [RealtyHunting](https://realtyhunting.com/igr-maharashtra-free-search/)
- **Maharashtra revised fees,** notified 11 Aug 2026:
  - search: ₹500 per 10-year period, or part of one, per document or property in the computerised system;
  - viewing a single-document property entry: ₹50;
  - banks keep a concessional ₹15 per application;
  - digitally signed certified copy: ₹100 for the first 20 pages, then ₹2 per page;
  - digitally signed Index copy: ₹25.

  The effective date is not stated — [SCC Online blog, 8 Sep 2026](https://www.scconline.com/blog/post/2026/09/08/maharashtra-revises-registration-fees-searches-copies-home-visits/)
- **Telangana:** Bhu Bharati replaced Dharani, launched April 2025 under the Telangana Bhu Bharati (Record of Rights in Land) Act, 2025. Agricultural-land ECs now come through Bhu Bharati at bhubharati.telangana.gov.in — [1acre.in](https://1acre.in/research/dharani-portal-telangana-bhu-bharati); [Deccan Herald](https://www.deccanherald.com/india/telangana/telangana-cm-revanth-reddy-launches-bhu-bharati-portal-to-replace-brs-eras-dharani-3493603); [Landeed Bhu Bharati EC](https://web.landeed.com/telangana/bhu-bharati-ec)
- **Andhra Pradesh** EC (government fee): ₹200 per certificate for up to 30 years; ₹500 beyond 30 years — [Godrej Properties guide](https://www.godrejproperties.com/blog/guide-to-apply-encumbrance-certificate-in-andhra-pradesh)
- **Karnataka Kaveri:** charges a per-year EC fee through kaverionline.karnataka.gov.in. No figure was found — [1acre Maharashtra EC guide](https://1acre.in/guides/maharashtra/encumbrance-certificate-maharashtra) (Karnataka mentioned in search results only); see Gaps
- Landeed has EC pages for TN (TNREGINET), Telangana, AP, Karnataka (certified EC, Bangalore), West Bengal (Kolkata) and MP. These pages show Landeed's state coverage — [Landeed TN EC](https://web.landeed.com/tamil-nadu/ec-encumbrance-certificate); [Landeed Karnataka certified EC](https://web.landeed.com/karnataka/certified-ec-encumbrance-certificate)

**CERSAI (Central Registry of Securitisation Asset Reconstruction and Security Interest)**
- Public search is open to individuals without login. Choose Public Search, then Asset-Based, enter the property details and pay online. Fee: ₹10 + GST (₹11.80) per search — [Housing.com CERSAI](https://housing.com/news/cersai/); [Finnable](https://www.finnable.com/finn-advice/cersai-charges/)
- Public users can also run a debtor-based search, by name or identification number, to see whether security interests are registered against an individual or entity — [Kotak](https://www.kotak.bank.in/en/stories-in-focus/loans/home-loan/what-is-cersai-full-form-login-charges-and-registration-process.html); [Bajaj Finserv CERSAI 2.0](https://www.bajajfinserv.in/know-about-cersai-2-0)
- The CERSAI 2.0 portal reportedly went live on 3 Aug 2020 — [Bajaj Finserv](https://www.bajajfinserv.in/know-about-cersai-2-0)
- A Bengaluru buyer's guide (June 2026) recommends a CERSAI search to find "hidden mortgages" — [PropNewz](https://www.propnewz.com/blog/cersai-search-hidden-mortgage-bengaluru-buyer-2026-06-13)
- The ₹50–₹500 figures often quoted relate to lenders *registering* a charge, not to searching — [Housing.com](https://housing.com/news/cersai/)

**Startups and service vendors**
- **Landeed:**
  - founded 2022; Y Combinator–backed;
  - pre-seed ₹19.5 crore;
  - seed $8.3M (Jan 2023), led by Draper Associates and Bayhouse Capital;
  - a seed extension from Paradigm Shift VC;
  - a $5M round (about ₹43.1 crore) led by 10x Founders Fund to launch "Landeed Labs" (AI/ML).

  — [Entrackr Jan 2023](https://entrackr.com/2023/01/proptech-startup-landeed-raises-8-3-mn-in-seed-round); [Inc42 $5M](https://inc42.com/buzz/landeed-bags-5-mn-to-boost-its-ai-ml-stacks); [Entrepreneur pre-seed](https://india.entrepreneur.com/news-and-trends/landeed-raises-inr-195-crore-in-pre-seed-funding/433206)
- Landeed's app is free to download. Its FAQ mentions "free and premium" options and points to the app for prices. It offers certified EC copies "typically in less than one hour" for AP, hardcopy delivery in 5–7 working days, and "search by owner" in Telangana. No public rupee price was found — [Landeed AP certified EC](https://web.landeed.com/products/andhra-pradesh/certified-ec); [App Store](https://apps.apple.com/app/id1600425050); [Landeed Telangana search by owner](https://web.landeed.com/products/telangana/search_by_owner)
- **NoBroker Legal Title Opinion** (accessed Dec 2026):
  - ₹14,999: apartment, commercial, or house/land with fewer than 2 survey numbers;
  - ₹17,999: project, agricultural land, or more than 2 survey numbers;
  - all include a 30+ year title search, encumbrance and loan verification, a "pending litigation search" and a written opinion;
  - no fixed turnaround.

  — [NoBroker legal title opinion](http://www.nobroker.in/legal/property-verification/legal-title-opinion)
- A NoBroker forum puts typical standalone legal checks at ₹10,000–30,000+ — [NoBroker forum](https://www.nobroker.in/forum/how-much-does-due-diligence-cost)
- **Vault Proptech** due diligence: ₹9,999, struck through from ₹15,000. Includes a 30-year title search, EC analysis, khata check and approvals, in 30–60 working days — [Vault Proptech](https://www.vaultproptech.com/services/due-diligence)
- **Square Yards** offers a title-search report covering ownership history, liens/mortgages and legal description. No price found — [Square Yards title search](https://www.squareyards.com/title-search)
- **Square Yards** also made transaction records public in 2022: 1.4 lakh buildings/projects, 8.6M transactions — [YourStory 2022](https://yourstory.com/2022/02/square-yards-price-transparency-real-estate-transaction-records/amp)
- **Zapkey / Propstack** (2022 data):
  - Zapkey is Propstack's data partner for sale, lease and mortgage registration data;
  - 20 free views on signup; registration details and agreement copies are sold "for a fee";
  - over 8M transactions; covers Maharashtra plus Bengaluru, Noida, Delhi and Hyderabad.

  No current price list was found — [Informist Media](https://www.informistmedia.com/trend-with-pricing-insights-proptech-firms-shake-up-realty-sector/)
- **Liases Foras:** a Mumbai non-broking real-estate research and data firm (RESSEX index) serving mortgage companies, funds and developers. It is a market-data provider, not a title tool. No pricing found — [CB Insights](https://www.cbinsights.com/company/liases-foras); [Moneylife](https://www.moneylife.in/article/new-index-launched-for-realty-market/2542.html)
- **Verified.RealEstate** (Chennai) offers due diligence and title verification to corporates — [Verified.RealEstate](https://corporate.verified.realestate/due-diligence-and-title-verification)
- **Title Square** advertises property title search and legal verification — [titlesquare.in](https://titlesquare.in/)

### Inferences
- A full auction-lot check combines four layers:
  1. state registration search or EC (30 years);
  2. a CERSAI asset- and debtor-based search (about ₹12);
  3. a court/DRT litigation search (₹1–99 via API);
  4. lawyer review (₹10k–18k retail).
- Automated layers can cost under ₹200 per lot. The lawyer opinion dominates the cost.
- Maharashtra's Aug 2026 repricing to ₹500 per 10-year search block materially raises the cost of automated 30-year title pulls there: about ₹1,500 per property against the older per-year rates.

### Gaps
- No results were found for PropLegit (search returned the US firm PropLogix) or "Property Kumbh".
- Not found: Karnataka Kaveri EC fee, TNREGINET EC fee, and Delhi (DORIS / e-search) access and fees.
- Landeed's actual rupee prices and any B2B or API offering were not found.
- Whether CERSAI debtor search accepts PAN/CIN as a key, and whether CERSAI offers bulk or API access to non-lenders, was not confirmed.
- No current Zapkey/Propstack pricing was found.

---

## 3. Has anyone combined auction listings with litigation or title checks?

### Takeaway
Yes, but only small private aggregators did it, and they first appeared or matured in 2026. **BankAuctionDeals** runs DRT/DRAT case checks on the parties to about 96% of live auctions and sells a per-property "Case & Risk Report". **LegiScore Marketplace** puts an AI "LegiScore Property Score" (AAA–C) on every auction listing. **Auction Dunia** and **NPA Experts** sell per-property title and litigation diligence as a service. The official PSB portals (IBAPI, now Baanknet; eBkray) and the large aggregator XpertARC give no independent title or litigation flag.

### Cited Findings
- **BankAuctionDeals:**
  - "We check DRT and DRAT records for the parties to each auction and flag the cases we find" (shows case number, parties, status, next hearing);
  - "22,695 of 23,522 live auctions checked for DRT & DRAT cases" / "DRT & DRAT cases checked on 96% of live auctions";
  - "Search 1,56,200+ verified bank, DRT, IBC and recovery auction listings";
  - Premium includes a "Case & Risk Report for each property";
  - Pricing: "₹2,500 for 3 months of every listing, or unlock one property for ₹199";
  - Title, ownership, encumbrance and possession risks are flagged only as the sale notice reports them. The site still says buyers "should still verify title, possession, encumbrances, litigation, dues".

  (Accessed 10 Dec 2026) — [bankauctiondeals.com](https://bankauctiondeals.com/)
- **LegiScore:**
  - "The credit bureau for property. AI title and risk ratings, AAA to C, for Indian lenders";
  - "every listing carries a LegiScore Property Score (LPS)" out of 1000 across five pillars: Title Integrity, Encumbrance & Financial, Litigation, Regulatory Compliance, Document Completeness;
  - "backed by 70+ government-portal searches and 100+ court searches";
  - no public pricing (demo-led);
  - its page calls IBAPI "a notice board, not a due-diligence tool".

  The page is dated 7 Jul 2026 and was updated 4 Dec 2026. These are vendor claims — [LegiScore](https://legiscore.in/blog/best-websites-bank-auction-properties-india)
- **Auction Dunia** (Bengaluru-focused) sells a title and encumbrance check (30-year EC) and a plain-English legal opinion. Its "six-point check" covers EC, litigation, mortgage type, schedule mapping, municipal record and land record. This is from a search snippet; the site did not render to the fetch tool — [auctiondunia.com](https://auctiondunia.com/); [Auction Dunia Bengaluru guide](https://auctiondunia.com/resources/auction-property-law/guide-buying-bank-auction-properties-bangalore)
- **NPA Experts:**
  - buyers send the listing and the Rule 8(6) sale notice;
  - the report covers "a title chain review, encumbrance history, possession status, pending litigation search" and a bid or walk-away call, in a "5-day turnaround";
  - checklist sources include the DRT portal, High Court case status and eCourts/NJDG;
  - price not stated; page updated 29 Jul 2026.

  — [NPA Experts](https://npaexperts.in/bank-auction/how-to-buy)
- **XpertARC** (SARFAESI/DRT auction platform):
  - FAQ: "We can facilitate document collection and referral to empanelled legal experts";
  - "Final legal opinion should be taken from a qualified advocate";
  - it lists EC, CERSAI and title chain as buyer checks but does not perform them;
  - "Zero Brokerage", with fees disclosed in writing.

  — [XpertARC FAQ](https://xpertarc.com/faq)
- **CityAir** offers "end-to-end auction property buying assistance, including legal checks" alongside DRT auction listings. Unverified vendor claim — [CityAir](https://cityair.in/auction-land-for-sale-in-durgapur-durgapur-by-debts-recovery-tribunal-21569.html)
- The bank does not warrant title and discloses only encumbrances "known to it". A pending Section 17 SA before the DRT is flagged as a reason to avoid a property — [LegiScore guide](https://legiscore.in/blog/how-to-buy-bank-auction-property-india-safely)
- A Chennai guide: "Proper legal, title and physical due diligence is essential" for DRT recovery-officer sales — [Verified.RealEstate community](https://community.verified.realestate/article/what-is-a-drt-auction-sale-and-why-do-banks-use-it-despite-sarfaesi/)
- **Non-Indian comparable:** Unwildered's "AI Property Auction Review" (launched 2026) does the equivalent for UK auction legal packs at £30 per report. It does not cover India — [Product Hunt](https://www.producthunt.com/products/unwildered-ai-property-auction-review)

### Inferences
- Combining auction listings with litigation checks is no longer white space. At least one aggregator (BankAuctionDeals) runs automated DRT/DRAT party matching at scale, and LegiScore positions a per-listing risk score.
- The gaps are depth and trust. BankAuctionDeals' title and encumbrance flags come from the sale notice itself, not from independent EC or CERSAI pulls. LegiScore's sources are not disclosed. No one appears to cross-check CERSAI, the state EC and court/DRT data automatically for every lot, with public pricing.
- Retail price anchors now exist: ₹199 per property unlock (BankAuctionDeals), and ₹10k–18k for a lawyer title opinion (NoBroker).

### Gaps
- Not verified independently: how accurate any of these platforms' DRT matching or scores are, their traffic or user counts, or their funding. None were found in Inc42, Entrackr or Tracxn coverage during this research.
- Not confirmed: whether Baanknet (the PSB Alliance successor to IBAPI) or the major aggregators (e.g., eauctionsindia, bankeauctions) added litigation flags. These were not specifically searched.

---

## 4. Legal constraints: DPDP Act 2023 and Rules 2025, eCourts terms, and rulings on scraping and republishing judgments

### Takeaway
The DPDP Act excludes personal data made public under a legal obligation (s.3(c)(ii)), which arguably covers court records. Commentators and the government still say scrapers do not get a blanket pass. The Rules' substantive obligations (notice, consent, security, rights) start around 13 May 2027. The bigger live risk is the Delhi HC right-to-be-forgotten framework (2026), which ordered legal databases including Indian Kanoon to disable name-based search for specified judgments; Indian Kanoon's appeal is pending. The eCourts terms disclaim reliability and do not grant reuse rights.

### Cited Findings
- **DPDP Rules timeline:**
  - notified 13 Nov 2025, gazetted 14 Nov 2025;
  - the publicly-available-data carve-out comes from s.3(c)(ii) of the Act, not the Rules.

  — [PIB backgrounder](https://pib.gov.in/PressReleasePage.aspx?PRID=2190655); [law.asia](https://law.asia/publicly-available-data-dpdpa/)
- **Phased commencement:**
  - definitions and Data Protection Board provisions took effect immediately (13 Nov 2025);
  - Consent Manager rules from about 13 Nov 2026;
  - core obligations from about 13 May 2027 (sources say 12, 13 or 14 May): notice, consent, security, breach reporting, retention, data-principal rights and Significant Data Fiduciary (SDF) duties;
  - the SPDI Rules 2011 stay in force in the meantime.

  A Delhi government annexure conflicts on Phase I dates — [AZB & Partners](https://www.azbpartners.com/bank/indias-digital-personal-data-protection-act-phased-rollout-and-key-compliance-milestones/); [Mondaq](https://webiis08.mondaq.com/india/data-protection/1706878/indias-digital-personal-data-protection-act-phased-rollout-and-key-compliance-milestones); [Delhi IT annexure](https://it.delhi.gov.in/sites/default/files/IT/generic_multiple_files/annexure-i.pdf)
- Some commentators say court records fall "entirely outside the Act" as data made public under a legal obligation — [India Briefing](https://www.india-briefing.com/news/india-dpdp-act-publicly-available-personal-data-46899.html/)
- Critics say s.3(c)(ii) does not define "made publicly available" or address scraping, caching, indexing or republication. Using the exemption "first requires verification of the source", so businesses cannot "indiscriminately scrape" — [Law School Policy Review, Jan 2026](https://lawschoolpolicyreview.com/2026/01/13/publicly-available-data-under-the-dpdp-act-the-limits-of-exemptions-in-ai-driven-processing/); [law.asia](https://law.asia/publicly-available-data-dpdpa/)
- The government has said in Parliament that scrapers of publicly available data must still comply with consent and other obligations. A 2024 Rajya Sabha statement said scraping remains subject to the IT Act — [IAPP](https://iapp.org/news/a/scraping-public-data-in-india-innovation-enabler-or-privacy-threat-); [law.asia on scraping](https://law.asia/india-data-scraping-regulation/)
- **eCourts terms:**
  - information is "for reference purposes only" and not for "any legal purposes";
  - e-Committee is not liable for any loss;
  - nothing on automated access.

  The separate copyright policy was not retrieved — [eCourts HC services terms](https://hcservices.ecourts.gov.in/hcservices/static/terms.php)
- By comparison, the Supreme Court website's copyright policy bars reproduction "without duly & prominently acknowledging the source" — [SCI website policies](https://www.sci.gov.in/website-policies/)
- **Right to be forgotten:**
  - Justice Sachin Datta (Delhi HC, 29 May; year not stated by LiveLaw, but the appeal coverage dates it to 2026) held the right to be forgotten is part of Article 21;
  - search engines and legal databases were directed to de-index or disable name-based search for the judgments covered;
  - the court treated Indian Kanoon as a publisher, not a passive intermediary.

  Indian Kanoon's appeal (Datar for IK) is pending before a Division Bench headed by Justice C. Hari Shankar, with notice issued Aug 2026. — [LiveLaw 19 Aug 2026](https://www.livelaw.in/high-court/delhi-high-court/indian-kanoon-right-to-be-forgotten-name-based-search-546426); [CourtKutchehry summary](https://www.courtkutchehry.com/pages/blog/delhi-high-court-right-to-be-forgotten-vs-indian-kanoon-judgment-access); [Bar & Bench masking guidelines](https://www.barandbench.com/news/right-to-be-forgotten-delhi-high-court-lays-down-guidelines-for-masking-personal-details-in-court-orders)
- The Supreme Court stayed a Madras HC direction to pull an acquittal judgment from Indian Kanoon — [SC Observer](https://www.scobserver.in/journal/when-a-name-becomes-a-sentence/)
- **Vendor disclaimers:** BankAuctionDeals says it is "a property listing aggregator, not a professional, legal, or financial advisor". XpertARC says its listing data is "for reference only" and the official sale notice governs — [BankAuctionDeals](https://bankauctiondeals.com/); [XpertARC FAQ](https://xpertarc.com/faq)

### Inferences
- A product that flags litigation on named borrowers in auction notices would process personal data of identifiable individuals (borrowers and guarantors). From about May 2027, relying only on s.3(c)(ii) is risky. Keep provenance logs for each record and give each record a purpose and retention period.
- Name-based search of judgments is the specific feature now under judicial attack. A DRT/court-flag product keyed by borrower name inherits that risk if courts extend the Datta framework to downstream aggregators.
- Corporate borrowers (companies) are not "data principals". The privacy risk is concentrated on individual borrowers and guarantors, and SARFAESI auctions of homes mostly involve individuals.
- Licensing from Indian Kanoon or eCourtsIndia moves the scraping risk upstream, but it does not remove the reseller's own obligations as a data fiduciary.

### Gaps
- No court ruling squarely on bulk *scraping* of eCourts or judgment sites (as opposed to republication and the right to be forgotten) was found.
- The full eCourts copyright and hyperlinking policy text was not retrieved.
- No MeitY or DPB guidance specifically addressing court-data aggregators was found.
- I did not find whether SARFAESI sale notices, which banks publish under Rule 8(6) of the Security Interest (Enforcement) Rules, would clearly qualify as data "made public under a legal obligation". This is plausible but untested.
