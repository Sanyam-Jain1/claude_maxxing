# Private Indian Bank / SARFAESI / DRT Auction Aggregators (state as of 10 Dec 2026)

Method note: Platform pages were fetched directly on 10 Dec 2026, unless a line says the figure came from a search snippet. Google Play figures come from Play India listing pages fetched the same day. "1L+" on Play India means 100,000+. Star ratings were parsed from the "Rated X stars" text on each listing, so treat them as approximate. eauctionsindia.com sits behind a Cloudflare bot challenge (HTTP 403), so its details come only from search snippets and third-party profiles. Housing.com (HTTP 406) and bloombergquint.com (DNS blocked in this session) could not be fetched either.

## Q1. Which private aggregators exist, who runs them, how they make money, and how big they are

### Takeaway
No single private player dominates. The market is crowded and mostly bootstrapped, and none of the players has a verifiable VC funding round. ForeclosureIndia/BankAuctions.in (4Closure, since 2009) and C1 India (bankeauctions.com/AuctionOnClick) are the incumbents. A 2025–26 wave of newer data-led entrants has appeared: BankAuctionDeals, eAuctionsNews, AuctionKhoj, AuctionHubIndia, TrueAuction, XpertARC and e-auctiondekho. The dominant model is a paywalled listing database: free teaser listings, then ₹1,000–₹12,000 one-time or term subscriptions that unlock notices, documents, contacts and alerts. A minority are free and ad- or lead-funded, or add success-fee and service models (due diligence, site visits, loans).

### Cited Findings

**A. Incumbent listing and e-auction businesses**

- **ForeclosureIndia.com / BankAuctions.in ("A Unit of M/S 4 Closure")**
  - Footer: "© 2009 – 2026 | ForeclosureIndia.com | A Unit of M/S 4 Closure" — [ForeclosureIndia premium page](https://foreclosureindia.com/premium-services)
  - Idea conceived Feb 2009 and portal launched 1 Nov 2009 by Yerneni Bhargav, Managing Partner of 4Closure. The page says 4Closure also runs an "STQC certified" e-auction platform for banks. It lists 28 bank approvals from 2010–2011, including SBI, PNB and Union Bank — [BankAuctions.in About Us](https://bankauctions.in/about-us)
  - Homepage claims, 10 Dec 2026: "24,585 live auctions", "213 cities with live auctions", "390 banks and lenders selling now", "4,00,000+ auctions listed since 2009". The nav claims "View all 1,501 banks". The About page says "collect auction notices every day from over 1,000 banks, NBFCs and financial institutions", "4 Lakh+ Properties listed" and "1 Lakh+ Gold Auctions". It also covers vehicles, gold, plant and machinery, and IBC "In Liquidation" assets — [ForeclosureIndia home](https://www.foreclosureindia.com/); [About](https://foreclosureindia.com/about-us)
  - Free tier: a "Free auctions — No registration needed" section, plus "Register & Get Alerts: Free account. Get daily email alerts when new auctions match your criteria." — [home](https://www.foreclosureindia.com/)
  - Premium pricing: "One payment, no automatic renewal", paid via Razorpay.
    - 3 months: ₹3,000, includes 6 months of archives
    - 6 months: ₹5,000, includes 1 year of archives
    - 12 months: ₹10,000, includes "Unlimited Years of Archives"
    - Every plan includes "Full details of every auction; Sale notices and documents; Daily email alerts for your cities; Past auctions (archive length by plan)."
    - Free registration gives "daily alerts and partial auction details."
    - Source: [Premium Services](https://foreclosureindia.com/premium-services)
  - Stated buyer services: "inspect the properties and participating in auctions on their behalf". It also does bank-side publicity: "The property is displayed in the site till it is sold" — [Play listing](https://play.google.com/store/apps/details?id=com.foreclosure.app); [About](https://foreclosureindia.com/about-us)
  - BankAuctions.in homepage currently shows live listings with the same listing-ID scheme as ForeclosureIndia (e.g., 2500426), so it is effectively a sister front-end — [BankAuctions.in](https://www.bankauctions.in/)
  - Android app "Foreclosure India" (developer 4Closure): 1L+ downloads, 279 reviews, ~2.8★, updated 4 Dec 2026 — [Google Play](https://play.google.com/store/apps/details?id=com.foreclosure.app)

- **C1 India Pvt Ltd: bankeauctions.com and AuctionOnClick.com**
  - bankeauctions.com is "a dedicated unit of C1 India Private Limited, offering an e-auction platform designed exclusively for the recovery of Non-Performing Asset (NPA). Since 2012". In other words, it is primarily an e-auction service provider that hosts the actual bidding for banks, not just a listing site. The page shows a self-reported "Visitor Count: 15,23,22,150" — [bankeauctions.com About](https://www.bankeauctions.com/about-us)
  - Staleness signal: the bankeauctions.com homepage carousel still shows "PROPERTY AUCTION … Date: January 2025" and an "08-Feb-2025" timestamp (fetched Dec 2026) — [bankeauctions.com](https://www.bankeauctions.com/)
  - C1's buyer-side listing subscription runs on AuctionOnClick.com:
    - Pan-India: ₹1,800 for 3 months (list ₹2,000), ₹3,150 for 6 months (₹3,500), ₹5,850 for 12 months (₹6,500)
    - "For any two states": ₹1,350, ₹2,250 or ₹3,600, with each additional state ₹100, ₹200 or ₹400
    - Features: "View Complete Auction Details, Download Auction Document/Notice, Download Property Pictures, Daily/Weekly Email Alert, Multiple City Email Alert, Advanced Search, Email Support"
    - Source: [AuctionOnClick Premium Services](https://auctiononclick.com/home/premiumServices)
  - AuctionOnClick's About text calls itself "the only website in India that lists all the properties…" and then says "Foreclosureindia.com bridges this gap…". This boilerplate appears to be copied from ForeclosureIndia — [AuctionOnClick](https://auctiononclick.com/home/premiumServices)
  - "Bankeauctions" Android app (C1 India): 50K+ downloads, 123 reviews, ~3.1★, last updated 12 Sep 2024 — [Google Play](https://play.google.com/store/apps/details?id=com.c1.bankeauctions)

- **eAuctionsIndia.com (Delhi)**
  - From search snippets of its own pages: it calls itself "India's leading online advertisement portal for e-auctions". It consolidates notices "from over 80 public and private sector banks, NCLT, and various financial institutions" across property, vehicles, plant and machinery, land and gold. A homepage snapshot showed "418 Live Vehicles, 17303 Live Properties, 134402 Old Properties". The snippet is about a year old and could not be verified live because of Cloudflare. It also has a "Liquidation eAuction" category for IBC sales — [eauctionsindia.com](https://www.eauctionsindia.com/); [About](https://www.eauctionsindia.com/about-us); [Liquidation](https://www.eauctionsindia.com/bank/liquidation-e-auction)
  - Tracxn profile says eAuctionsindia (Delhi) "has not raised any funding yet". This comes from a search snippet; the Tracxn page itself returned empty when fetched — [Tracxn](https://tracxn.com/d/companies/eauctionsindia/__KbSPIlRx1ylUjokxOFjfSWKYX4W7vyUuhr3CoMvD5qA); a Crunchbase stub also exists — [Crunchbase](https://www.crunchbase.com/organization/eauctions-india)
  - A Play app "Eauctions India: Bank Auctions" (package com.eauctionindia, developer "APPGID") has 1L+ downloads, 403 reviews and ~4.4★, updated 30 Oct 2026. Its description reads: "Search by city, state, budget, category and auction date. Save auctions, track deadlines and get alerts for new opportunities." The listing does not name eauctionsindia.com as its website (its privacy policy is hosted on freeprivacypolicy.com), so the link to the website is unconfirmed — [Google Play](https://play.google.com/store/apps/details?id=com.eauctionindia)
  - Pricing: no pricing or subscription page could be retrieved. Search snippets say several category pages advertise free access — [search result pages on eauctionsindia.com](https://www.eauctionsindia.com/search)

**B. 2025–2026 data-led entrants**

- **BankAuctionDeals.com ("India's Property Auction Intelligence")**
  - Self-description: "a nationwide aggregator of bank auction properties under the SARFAESI Act". Claims "1,56,200+ Auction Properties Listed", "1049+ Banks & NBFCs Tracked", and "DRT & DRAT Cases Checked". It aggregates "from 200+ banks and financial institutions… updated daily". It positions as "an information aggregator — not a broker, not an intermediary" — [About](https://www.bankauctiondeals.com/about)
  - Features: search, map search, calendar, "Ending Soon", "Re-auctions", and "Deals Below Market". Free accounts get a weekly email digest; Premium gets same-day alerts. Free WhatsApp channels broadcast new auctions by state — [About](https://www.bankauctiondeals.com/about); [Pricing FAQ](https://www.bankauctiondeals.com/pricing)
  - Pricing:
    - "Unlock a single property for ₹199 (one-time, from the listing page)"
    - "Premium is ₹2,500 for 3 months and opens every listing — Case & Risk Reports with DRT & DRAT case flags, source notices, completed-auction archive access, previous-round comparison where available, risk filters and daily precision alerts"
    - "No. Premium is a one-time payment for 3 months, not a recurring subscription". Payments go through Cashfree.
    - Source: [Pricing](https://www.bankauctiondeals.com/pricing)
  - Legal check (partial): the Case & Risk Report covers "DRT and DRAT cases we find for the auction's parties — case number, parties, status and next hearing — … a SARFAESI sale-procedure compliance audit with citations, and prior auction history". It adds: "It is not a title search or a legal opinion" — [Pricing](https://www.bankauctiondeals.com/pricing)
  - Company: the terms say the site is "operated by BankAuctionDeals". No legal entity, founder or funding was found — [Terms](https://www.bankauctiondeals.com/terms); a search for the founder or company returned nothing.

- **eAuctionsNews.com (Android developer "nexasql")**
  - Free search across "220 lenders", where "Every listing links to the bank's own sale notice". It is available in English plus all 22 Eighth-Schedule languages (machine-translated) and has a Telegram channel — [eAuctionsNews](https://eauctionsnews.com/); [About](https://eauctionsnews.com/about)
  - Sources, stated explicitly: "Several times a day we collect public auction notices from the portals banks use: BAANKNET, used by the public-sector banks; bankeauctions.com; AuctionTiger; bank websites". The footer says it "lists public e-auction notices from BAANKNET, bankeauctions.com, AuctionTiger, Axis Bank and HDFC Bank" — [About](https://eauctionsnews.com/about); [How it works](https://eauctionsnews.com/how-it-works)
  - Its Play app claims "Browse 10,000+ live bank auctions". The app has 100+ downloads and was updated 20 Oct 2026 — [Google Play](https://play.google.com/store/apps/details?id=com.eauctionsnews.app)
  - Monetization: none visible. It appears free; no paid tier was found.

- **AuctionKhoj.com**
  - "23,230 live auctions from SARFAESI, DRT and IBC sale notices". The homepage also shows "7,175 Auctions this week, 665 Cities, 227 Banks & lenders, 55,992 Properties for sale". It offers free email alerts and shows an "Advertisement" slot, so it appears ad-funded — [AuctionKhoj](https://auctionkhoj.com/)
  - Sources: "official websites of public sector, private sector and co-operative banks, government-backed and private e-auction platforms such as BAANKNET, notices published on the Insolvency and Bankruptcy Board of India (IBBI) website for liquidation sales, orders and sale proclamations connected with Debt Recovery Tribunals, and notices published in newspapers" — [About](https://auctionkhoj.com/about)

- **XpertARC (Navodayan Proptech Pvt Ltd, Gurugram)**
  - "XpertARC, a product of Navodayan Proptech Pvt. Ltd., is India's dedicated platform for bank auction properties under the SARFAESI Act and DRT proceedings". Claims "2,75,137+ Verified Auction Listings", "200+ Banks, ARCs & NBFCs" and "0% Brokerage — Completely Free". It offers "End-to-End Auction Support… EMD submission, bidding guidance, and possession" and "Legal & Documentation Help" — [About](https://xpertarc.com/about)
  - The homepage claims "2,976 Live Auctions", "3,25,000+ Registered Bidders", a borrower-name filter, a physical/symbolic possession filter, and a "Nearby auctions on map" feature in the app. It belongs to a group with sister brands XpertAuction, XpertRecovery, XpertLegal, XpertVerify and others — [XpertARC](https://xpertarc.com/)
  - Its Play listing says sourcing covers "SARFAESI Act, DRT, and NCLT/IBC proceedings" and "Real Property Photos… uploaded during property verification". The app has only 500+ downloads (updated 1 May 2026), which is far below the 3.25 lakh "registered bidders" claim — [Google Play](https://play.google.com/store/apps/details?id=com.xpertarc.app); AppBrain also shows the developer with a single app in the under-1K band — [AppBrain](https://www.appbrain.com/dev/Navodayan+Proptech+Private+Limited/)

- **e-auctiondekho (Omnistack innovation)**
  - Website claims "50K+ Active Users, 100K+ App Downloads, 2M+ Page Views, 100K+ Properties Listed, 500+ Cities Covered". Its services include "Due Diligence… title checks, legal clearances, encumbrance certificates, and property valuation", "Loan Approval", "Property Visit… Guided property inspections" and "Auction Process" guidance. It runs a broker "Partner Program" and cross-sells personal loans: "quick personal loan of up to ₹5,00,000 with ZapCash" — [eauctiondekho.com](https://www.eauctiondekho.com/)
  - The Play app claims "Zero Subscription Fees — Free access for all users". It has 10K+ downloads, 672 reviews and ~4.4★, updated 5 Aug 2026 — [Google Play](https://play.google.com/store/apps/details?id=com.eauctiondekho). That conflicts with the site's "100K+ App Downloads". AppGoblin estimates ~16.9K installs and ~2.4K MAU — [AppGoblin](https://appgoblin.info/apps/com.eauctiondekho)

- **AuctionHubIndia (Hunkaar Software Labs (OPC) Pvt Ltd, Bhopal)**
  - Show HN post: it "Uses AI agents to parse and process unstructured notices into clean, searchable property data" and offers "Free downloads of up to 4 listings before subscription" — [Hacker News](https://news.ycombinator.com/item?id=45178136)
  - Pricing: "₹1,499 /month" or "₹11,999 /year (₹999/month)", both with "Full auction database access, Advanced search filters, Email alerts & notifications". It claims "Verified SARFAESI & NPA auctions from 30+ top Indian banks". The registered address is in Arera Colony, Bhopal — [Pricing](https://www.auctionhubindia.com/pricing)
  - Play app: 1K+ downloads, 17 reviews, ~4.9★, updated 9 Dec 2026 — [Google Play](https://play.google.com/store/apps/details?id=com.auctionhubindia.android)

- **TrueAuction.in (Play developer listed as an individual, Ramesh Chand Meena)**
  - Claims "12756+ Live Active Auction Properties", "80+ Banks & NBFC Auction Sources", "897+ Cities", and "10,155+ Happy Customers" — [TrueAuction](https://trueauction.in/)
  - Pricing: ₹2,299 for 3 months; ₹3,599 for 6 months (list ₹6,000); ₹6,499 for 12 months (list ₹12,000). Plans include notices, EMD forms, bank officer contacts, photos, videos and map, and daily mobile and email alerts — [Pricing](https://trueauction.in/pricing)
  - The Play listing says plans start "at ₹299", including a 1-month plan, and claims "1,600+ verified bank auction properties". It has 1K+ downloads — [Google Play](https://play.google.com/store/apps/details?id=com.trueauction.app). The two sources are inconsistent on both price and inventory.

- **FindAuction (findauction.in)**
  - The site returned 403 when fetched.
  - The Play app (developer "FindAuction") is described as a "Bank Auction App", bilingual Hindi/English, covering "500+ शहरों" (500+ cities). It says "हर दिन नए properties और corrigendum notices जोड़े जाते हैं" (new properties and corrigendum notices are added every day) and includes an in-app PDF viewer for official notices. It has 1L+ downloads, 180 reviews and ~3.6★, but was last updated 6 Nov 2025 — [Google Play](https://play.google.com/store/apps/details?id=in.findauction.twa)

- **Other small apps and sites (low scale)**
  - BanksAuctions.com: Play app 500+ downloads, updated 5 Dec 2026, browse without an account — [Google Play](https://play.google.com/store/apps/details?id=com.banksauctions.app)
  - "Eauction India" (FS DevApps): 1K+ downloads; mentions NCLT auctions and "500+ cities" — [Google Play](https://play.google.com/store/apps/details?id=com.india.eauction)
  - eauctionindia.co.in: "India's Premier Bank eAuction Portal" with no other detail — [site](https://eauctionindia.co.in/)
  - Auction Bank India (Hyderabad): Crunchbase stub only — [Crunchbase](https://www.crunchbase.com/organization/auction-bank-india)
  - BankAuctionDeals-style sites also exist under other names, e.g., eauctionhunt.com (geo-blocked: "This service is available only in India") — [eauctionhunt.com](https://eauctionhunt.com/)

**C. Regional and service-led players (success fee or consulting)**

- **ChennaiBankAuction.com (Tamil Nadu only)**
  - Membership: ₹1,000 for 1 month, ₹2,000 for 3 months, ₹3,500 for 6 months, ₹6,000 for 1 year. "No Auto-Renewal – One-Time Payment".
  - Covers "Banks, NCLT, DRT, ARC, NBFCs and Court Auctions across Tamilnadu" and "170+ organizations", with "Daily updates of 40–100 new auction properties". Alerts go out by email, Telegram and WhatsApp.
  - Claims "15,000+ Happy Customers" and "15+ years".
  - Source: [ChennaiBankAuction](https://chennaibankauction.com/)

- **Auction Bazaar (auctionbazaar.com; Tracxn lists it as Secunderabad, unfunded)**
  - Free plan: "Weekly Customized Auction Property Alerts… Virtual Assistance"
  - Popular plan: "Daily Customized property alerts, Encumbrances Search Report- 20 Properties, Price Analysis, Legal Analysis and Report, Virtual Tour 5 Chosen Properties"
  - Pro plan: adds a "Dedicated relationship manager, Property visit assistance, Free consultation upto 50 properties, Assistance from identification of property till registration"
  - Prices are not published (Gumroad shows "₹0+ a year") — [Gumroad membership page](https://auctionbazaar.gumroad.com/l/membership)
  - Tracxn snippet listing Auction Bazaar, Auction Tiger and Auction Focus as unfunded peers — [Tracxn via search](https://tracxn.com/d/companies/eauctionsindia/__KbSPIlRx1ylUjokxOFjfSWKYX4W7vyUuhr3CoMvD5qA)

- **Tandora (Chennai; launched 28 May 2026)**
  - Bills itself as "India's First Digital Marketplace for Auction Properties"
  - Founders: G. Vignesh Rajan (Founder/MD) and M. E. Dhanumadya (Founder/Director). It is a JV between Jeevan Group (a Chennai NPA-resolution and debt-syndication firm) and Mind Spark Technologies (Florida).
  - Footprint: Tamil Nadu only, covering 18+ districts, with expansion planned to Karnataka, Telangana and AP. It says it is empaneled with banks and ARCs.
  - Services: legal and physical due diligence, auction participation, loan assistance, title transfer and possession.
  - Fee model: not disclosed.
  - Sources: [press release via SCN Wire](https://vmpl.scnwire.com/2026/05/tandora-launches-indias-first-digital.html); [Business Standard/ANI PR](https://www.business-standard.com/content/press-releases-ani/tandora-launches-india-s-first-digital-marketplace-for-auction-properties-126052800838_1.html) (BS page returned 403; details via search snippet)

- **Homish (homish.in)**
  - Its blog says "Our full auction model will launch in July 2026" and advertises "zero upfront fees and pay only on success", i.e. a success fee. Services listed are legal checks, valuations, sale deed and utilities — [Homish blog](https://www.homish.in/blogs/auction/foreclosureindia-vs-the-rest-a-2026-auction-aggregator-comparison-for-indian-investors)

- **LegiScore (LawyerDesk Advocacy Pvt Ltd, Hyderabad/Visakhapatnam)**
  - A title-rating company that also runs a "LegiScore Marketplace, which pulls verified auction listings together and adds an independent title-risk rating that none of the others provide" — [LegiScore blog, Dec 2026](https://legiscore.in/blog/best-websites-bank-auction-properties-india); [LegiScore](https://legiscore.in/)

- **360Ghar (Gurugram)**
  - Has a bank/court auctions page, but it currently reads "Auction listings are under review", i.e. paused — [360Ghar](https://360ghar.com/bank-auctions)

**D. Funding**

- No search turned up a priced VC round for any bank-auction aggregator. The closest proptech rounds found (Propsoch's $2M seed; PropertyPistol's ₹45 Cr in 2023) are not auction businesses — [search summary sources: Propsoch](https://startuparticle.com/real-estate/2026/06/propsoch-raises-2-million-seed-funding-to-fix-indias-broken-home-buying-experience/), [Inc42 PropertyPistol](https://inc42.com/buzz/proptech-startup-propertypistol-raises-inr-45-cr-from-icici-bank-equity-partners-india/)

### Inferences
- Nearly all players monetize information access: short-term (3–12 month) one-time payments, with no auto-renewal as a common selling point. This fits a buyer who is "in market" for a few months. The price band clusters at ₹1,800–₹3,000 per quarter: AuctionOnClick ₹1,800, ChennaiBankAuction ₹2,000, TrueAuction ₹2,299, BankAuctionDeals ₹2,500, ForeclosureIndia ₹3,000.
- The two incumbents (4Closure, C1 India) are also e-auction service providers or agencies paid by banks. Their buyer listings double as lead generation and bank-side publicity, so they have a two-sided model.
- Claimed scale is inflated or inconsistent in several cases:
  - XpertARC claims 3.25 lakh registered bidders but has 500+ app installs.
  - e-auctiondekho claims 100K+ downloads but Play shows 10K+.
  - TrueAuction shows 12,756 live auctions on its site but 1,600 in its Play text.
- Live inventory across the serious aggregators converges at about 20,000–25,000 live auctions at any time: ForeclosureIndia 24,585, AuctionKhoj 23,230, and BankAuctionDeals' ~25,000–26,000 a month in Sep–Nov 2026. This suggests they all scrape essentially the same pool (BAANKNET, bankeauctions.com/C1, AuctionTiger, bank sites, IBBI).
- Only the oldest, simplest apps (ForeclosureIndia, the APPGID "Eauctions India" app, FindAuction) have reached 1 lakh+ Android installs. All 2025–26 entrants are under 10K installs on Play, apart from e-auctiondekho.

### Gaps
- eauctionsindia.com: founding year, owners, current live counts and whether it has paid tiers could not be verified (Cloudflare 403). It is also unconfirmed whether the 1L+ "Eauctions India" Play app (developer APPGID) belongs to it.
- BankAuctionDeals: legal entity, founders, launch date and traffic are unknown.
- Traffic data (Similarweb etc.) was not retrieved for any site.
- Tracxn pages could not be fetched directly; funding status relies on search snippets.
- **Not found at all:** "BidForAsset" (search returned only the US Bid4Assets), "sarfaesiauction", "propertyauctionindia" and "auctionindia" as distinct Indian platforms. Either they don't exist under those names, are defunct, or have no indexed presence.

## Q2. Bank-auction sections inside horizontal portals (99acres, MagicBricks, Housing.com, NoBroker, Square Yards, Assetzilla)

### Takeaway
None of the big horizontal portals runs a meaningful buyer-side bank-auction aggregator in 2026. NoBroker hosts some individual auction listings and pushes its paid legal due diligence. MagicBricks' auction activity (2016–2019) was seller-side: it hosted e-auctions for banks such as IOB. Housing.com publishes only editorial guides. No auction section was found on 99acres, Square Yards or Assetzilla.

### Cited Findings
- **NoBroker**
  - Has individual auction listing pages, e.g. "Bank Auction Property - PM Complex Narhe, Pune" — [NoBroker listing](https://www.nobroker.in/bank-auction-property---pm-complex-narhe_pune-prjt-8a9fb3839496b215019496fe67cf1a9d)
  - Its forum promotes a "NoBroker's Auction Property Listing portal" — [NoBroker forum](https://www.nobroker.in/forum/where-to-find-auction-properties/)
  - Its blog pitches its paid legal due diligence for auction buyers (search snippet) — [NoBroker blog](https://www.nobroker.in/blog/bank-auction-property)
- **MagicBricks**
  - 2016 report: "Realty portal Magicbricks to begin online auction of unsold properties" — [Business Standard 2016](https://www.business-standard.com/article/companies/realty-portal-magicbricks-to-begin-online-auction-of-unsold-properties-116021201033_1.html)
  - Launched an e-auction platform in 2017 — [Tribune](https://www.tribuneindia.com/news/archive/tribune-realty/enter-the-era-of-e-auction-733111/)
  - Partnered with IOB to auction 500+ repossessed properties worth over ₹800 crore (2019, dated) — [OnlineMarketplaces](https://onlinemarketplaces.com/articles/magicbricks-and-indian-overseas-bank-to-hold-auction-for-repossessed-properties)
  - BloombergQuint reported MagicBricks partners including SBI, IOB, Union Bank, PNB Housing and Federal Bank (search snippet; page unreachable from this session) — [BloombergQuint](https://www.bloombergquint.com/business/property-portals-are-aiding-recoveries-for-banks)
  - No current (2026) MagicBricks bank-auction listing page was found.
- **Housing.com**
  - Has only news and guides (e.g., a "bank-auction" tag) — [Housing.com tag](https://housing.com/news/tag/bank-auction)
  - Its 2025 guide lists ForeclosureIndia as an "Independent aggregator for bank auction notices" (search snippet; page returned 406) — [Housing.com guide](https://housing.com/news/investing-in-bank-auction-properties/)
- **99acres:** no bank-auction section found in searches — [search results](https://tradebrains.in/money/?p=10409) (no 99acres auction content surfaced)
- **Square Yards:** `squareyards.com/bank-auction-properties` returns 404 and no auction section was found — [Square Yards URL](https://www.squareyards.com/bank-auction-properties)
- **Assetzilla:** the homepage has no "auction" mentions (it has an "All Banks" nav item, apparently for bank-approved projects) — [Assetzilla](https://www.assetzilla.com/)

### Inferences
- Horizontal portals have left buyer-side auction discovery to niche aggregators. Auction listings don't fit their broker or builder lead economics. Their involvement has been seller-side (hosting bank e-auctions) or content and SEO.

### Gaps
- Whether MagicBricks' bank e-auction arm still operates in 2026 could not be confirmed.
- Whether NoBroker's auction section has meaningful inventory could not be confirmed.

## Q3. Does any aggregator show auction HISTORY (past rounds, failed auctions, reserve-price changes) or price analytics?

### Takeaway
Yes. Since 2025–26, a few newer players explicitly track re-auctions and reserve cuts:
- **BankAuctionDeals** is the most developed: a re-auction tracker, "Reserve Reduced" badges, previous-round comparison, re-auction alerts and a public market index.
- **eAuctionsNews** is free and shows per-listing "Reserve cut X% · Nth auction · was ₹Y".
- **AuctionKhoj** has "Price Drops" and "Past Auctions" sections.

Incumbents offer only archives of past notices behind a paywall (ForeclosureIndia, ChennaiBankAuction's "Last Auction History"). Most apps show no history at all.

### Cited Findings

**Platforms with explicit round, reserve-history or price-drop features**

- **BankAuctionDeals**
  - Re-auction tracker page: "5,264 re-auctioned bank properties, including lower, same, and higher reserve-price rounds". Listings carry badges such as "Re-auction" and "Reserve Reduced" — [Re-auctions & Reserve Reductions](https://www.bankauctiondeals.com/price-drops)
  - Premium re-auction alerts: "When a property you saved goes unsold and the bank re-lists it for a fresh auction (usually at a reduced reserve price), we email you automatically with the new reserve, the price change, and a link to the new listing." — [Pricing FAQ](https://www.bankauctiondeals.com/pricing)
  - Premium includes "completed-auction archive access, previous-round comparison where available". The Case & Risk Report includes "previous-round history" and "prior auction history" — [Pricing FAQ](https://www.bankauctiondeals.com/pricing)
  - Price analytics, deals page: "7,374 live auctions where the reserve price sits below our validated market-value estimate". It shows per-listing "55 % below market" and points to a "separate re-auctions & reserve reductions tracker" for "properties whose reserve was cut after an earlier failed round" — [Deals](https://www.bankauctiondeals.com/deals)
  - Public "India Bank Auction Index" (trailing 12 months, updated 10 Dec 2026):
    - "1,55,908 Auction properties tracked; 27,959 added in the last 30 days; ₹1.82 lakh Cr Total reserve value; ₹25.00 L Median reserve price; 979 Lenders tracked; 52,068 Validated below-market deals; 22.4% median discount; 21,195 Re-auctions detected; 10.0% median reserve cut; 28.2% 90th-percentile validated discount"
    - Plus monthly volumes, state tables and monthly market reports
    - "free to cite with attribution"
    - Source: [Auction Index](https://www.bankauctiondeals.com/insights)

- **eAuctionsNews (free)**
  - Quick filters: "Price drops 1,198"
  - Sort option: "Biggest price drop"
  - Listing card example: "State Bank of India Residential · Flat Reserve cut 5.4% 4th auction 1,098 sq ft Physical possession live now ₹35.00 L was ₹37.00 L ₹3,188/sq ft"
  - It shows round number, percentage cut and previous reserve, plus price per sq ft.
  - Source: [eAuctionsNews](https://eauctionsnews.com/)

- **AuctionKhoj**
  - The site navigation includes "Price Drops", "Price Drop Auctions", "Past Auctions" and "Properties for Sale (Auction Awaited)" — [AuctionKhoj](https://auctionkhoj.com/). The guessed URL `/price-drops` returned 404, so the actual page content was not inspected.
  - Its About page says: "When we become aware that an auction date has passed or a notice has been withdrawn or changed, we update or archive the listing." — [About](https://auctionkhoj.com/about)

**Platforms with archives or history but no explicit reserve-change tracking**

- **ForeclosureIndia:** Premium includes "Past auctions (archive length by plan)" ("6 Months of Archives" up to "Unlimited Years of Archives"). There is no stated linking of rounds per property and no price-drop signal — [Premium](https://foreclosureindia.com/premium-services)
- **ChennaiBankAuction:** every membership lists "Last 4 Years Auction data" and "Last Auction History" — [ChennaiBankAuction](https://chennaibankauction.com/)
- **eAuctionsIndia.com:** shows an "Old Properties" count (134,402 in a ~1-year-old snippet), implying an archive of past notices. Whether it links rounds or shows reserve changes is unverified — [eauctionsindia.com via search snippet](https://www.eauctionsindia.com/)
- **Auction Bazaar:** paid plans include "Price Analysis" (undefined; consultative rather than a data feature) — [Gumroad](https://auctionbazaar.gumroad.com/l/membership)

**Platforms where no history or price-drop feature was found** (based on fetched pages and store text)

- XpertARC (filters incl. possession and borrower name; no history) — [XpertARC](https://xpertarc.com/)
- e-auctiondekho — [site](https://www.eauctiondekho.com/)
- AuctionHubIndia (HN post does not mention history) — [HN](https://news.ycombinator.com/item?id=45178136)
- TrueAuction — [pricing](https://trueauction.in/pricing)
- FindAuction (tracks "corrigendum notices" but no history) — [Play](https://play.google.com/store/apps/details?id=in.findauction.twa)
- BanksAuctions.com ("Reserve prices and availability can change") — [Play](https://play.google.com/store/apps/details?id=com.banksauctions.app)
- C1's AuctionOnClick (premium feature list has no history) — [AuctionOnClick](https://auctiononclick.com/home/premiumServices)
- Eauction India (FS DevApps) — [Play](https://play.google.com/store/apps/details?id=com.india.eauction)
- Tandora and Homish (service models; no data features described)

### Inferences
- Reserve-price history is now a differentiator among new entrants, but it is reconstructed from scraped notices, matching re-listed properties across rounds. It is not sourced from the banks. BankAuctionDeals' own wording ("where available", "detected") signals imperfect matching.
- BankAuctionDeals' index figures give a useful benchmark: about 21,000 re-auctions detected out of about 156,000 properties in 12 months (~14%), with a 10% median reserve cut per re-auction round. Bank practice may produce more re-auctions than this, because the detection may undercount.
- No platform found shows the explicit count of failed auctions for a property as a headline field. eAuctionsNews' "4th auction" label is the closest: round number implies three prior unsuccessful rounds. Nor does any show a full reserve-price time series (only "was ₹X" or previous-round comparison).

### Gaps
- Could not log in to verify how deep BankAuctionDeals' "previous-round comparison" or ForeclosureIndia's archive goes (e.g., whether rounds are linked per property).
- AuctionKhoj's Price Drops and Past Auctions pages were not inspected (wrong URL guessed).
- eauctionsindia.com's property pages were inaccessible (Cloudflare).

## Q4. How aggregators source data, and evidence on accuracy, staleness and complaints

### Takeaway
Aggregators scrape or collect notices from the official and SP portals (BAANKNET, C1's bankeauctions.com, AuctionTiger, bank websites, IBBI liquidation notices, DRT, newspapers). They then structure the PDFs, often with AI. The main documented weakness is staleness: listings miss reserve cuts, postponements or withdrawals, or stay live after the sale. Critiques come mostly from competitors, and low app ratings point the same way. No independent press investigation or Reddit thread on aggregator accuracy was found.

### Cited Findings
- **Sourcing statements**
  - eAuctionsNews collects notices "from the portals banks use: BAANKNET… bankeauctions.com, AuctionTiger, bank websites" — [About](https://eauctionsnews.com/about)
  - AuctionKhoj lists BAANKNET, bank sites, IBBI liquidation notices, DRT proclamations and newspapers — [About](https://auctionkhoj.com/about)
  - BankAuctionDeals: "We update our database daily from 200+ bank websites and official auction notices". Each listing is "cross-checked against" the bank's notice — [Pricing FAQ](https://www.bankauctiondeals.com/pricing)
  - AuctionHubIndia: "transform complex PDF documents into structured… listings" — [About](https://www.auctionhubindia.com/about)
- **Staleness critique (competitor):** Homish says of ForeclosureIndia: "The data can be out-of-date and auction dates can also change meaning a lot of wasted time" and "No support is provided whatsoever". It calls ForeclosureIndia "a notice board". The source is a competitor with a commercial interest — [Homish](https://www.homish.in/blogs/auction/foreclosureindia-vs-the-rest-a-2026-auction-aggregator-comparison-for-indian-investors)
- **Staleness critique (title-tech vendor, Dec 2026):** "Listings can be stale, duplicated, or missing key notice updates (a reserve price cut, a postponed date)… Aggregator sites in particular sometimes keep old listings live well after an auction has concluded or been withdrawn. Always confirm the auction is still active on the originating bank's page or IBAPI" — [LegiScore](https://legiscore.in/blog/best-websites-bank-auction-properties-india)
- **Staleness evidence observed directly:**
  - bankeauctions.com's homepage banner is still dated "January 2025", and its Android app was last updated Sep 2024 — [bankeauctions.com](https://www.bankeauctions.com/); [Play](https://play.google.com/store/apps/details?id=com.c1.bankeauctions)
  - FindAuction's app was last updated Nov 2025 — [Play](https://play.google.com/store/apps/details?id=in.findauction.twa)
  - 360Ghar's auction listings are "under review" — [360Ghar](https://360ghar.com/bank-auctions)
- **User ratings as a proxy:** ForeclosureIndia app ~2.8★ (279 reviews), C1 Bankeauctions ~3.1★ (123 reviews) and FindAuction ~3.6★ (180 reviews). Newer apps score 4.4–4.9★, but on small review counts — [ForeclosureIndia Play](https://play.google.com/store/apps/details?id=com.foreclosure.app); [C1 Play](https://play.google.com/store/apps/details?id=com.c1.bankeauctions); [FindAuction Play](https://play.google.com/store/apps/details?id=in.findauction.twa)
- **Press on buyer risk generally (not aggregator-specific):** a JLL economist cited saying such properties usually transact at a 10–25% discount to market (2019) — [Business Standard 2019](https://www.business-standard.com/article/pf/yes-auctioned-properties-are-cheaper-but-do-your-homework-on-legal-issues-119111801560_1.html)
- **Disclaimers are universal:** e.g., BankAuctionDeals: "all listing data is provided 'as is'… verify details directly with the concerned bank" — [About](https://www.bankauctiondeals.com/about); BanksAuctions: "Always verify the latest notice, documents, and dates with the bank before you bid" — [Play](https://play.google.com/store/apps/details?id=com.banksauctions.app)

### Inferences
- Staleness and missed corrigenda are what newer entrants differentiate on: AuctionKhoj archives passed auctions, FindAuction adds corrigenda daily, and BankAuctionDeals cross-checks against notices. This implies the problem is real, even though the documented complaints are mostly from competitors.
- Because aggregators depend on the same upstream SP portals, any reserve-history product is limited by how consistently banks re-use property identifiers across rounds.

### Gaps
- No Reddit (r/IndiaInvestments, r/indianrealestate) or consumer-forum threads specifically reviewing these aggregators surfaced in search. No independent news investigation of aggregator accuracy was found.
- No consumer-court cases or refund complaints were found against paid aggregators.
