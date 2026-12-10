# Foreign analogues: businesses built on foreclosure, distressed-property and judicial-auction data (for an Indian bank-auction data product)

Research date: 10 Dec 2026. Figures are dated inline. "Search snippet" means the figure came from a search-engine summary of the cited page and was not re-read on the page itself; treat those with more caution.

## 1. United States: ATTOM/RealtyTrac, Auction.com, Xome, Hubzu, Foreclosure.com, PropertyRadar, RealtyBid, Bid4Assets, Zillow

### Takeaway
The US market splits into (a) **data aggregators** that sell public-record foreclosure filings by subscription, API or bulk licence (ATTOM, which absorbed RealtyTrac; PropertyRadar/ForeclosureRadar; Foreclosure.com), and (b) **auction marketplaces** that are paid mainly through a buyer's premium of about 5% (Auction.com, Xome, Hubzu, RealtyBid, Bid4Assets). The best published outcome statistics come from the largest marketplace, not the data vendors. Auction.com's quarterly "Auction Market Dispatch" reports a foreclosure-auction **sales rate** (the share sold to third parties rather than reverting to the lender; 45.5% in Q3 2026), price as a share of market value, and credit-bid or reserve as a share of value. That is possible because about 40% of US foreclosure auctions run on its platform. ATTOM publishes REO counts (bank repossessions), not sale-versus-revert rates. PropertyRadar is the closest analogue to a "trustee-sale outcome tracker": it records postponements, cancellations and sales county by county in 8 western states, updated every 15 minutes on sale day.

### Cited Findings

**ATTOM Data Solutions (owns the RealtyTrac foreclosure dataset and brand lineage)**
- ATTOM's 2025 year-end report: 367,460 US properties had foreclosure filings in 2025 (+14% vs 2024). Foreclosure starts: 289,441 (+14%). REO repossessions: 46,439 (+27%). Average time to foreclose for Q4 2025 completions: 592 days (−22% YoY). — [ATTOM 2025 Year-End Foreclosure Market Report](https://www.attomdata.com/news/most-recent/2025-year-end-foreclosure-market-report/)
- Methodology: the report uses "publicly recorded and published foreclosure filings collected in more than 3,000 counties nationwide" covering more than 99% of the US population. It counts three phases: Default (NOD, Lis Pendens), Auction (Notice of Trustee Sale, Notice of Foreclosure Sale) and REO (property repurchased by the bank). Only the most recent filing per property per period is counted, and a repeat filing of the same type within the state's expected foreclosure timeframe is excluded. — [ATTOM 2025 Year-End report](https://www.attomdata.com/news/most-recent/2025-year-end-foreclosure-market-report/)
- ATTOM describes itself as covering "160+ million U.S. properties", delivered through APIs, bulk licensing, cloud delivery (Snowflake, Databricks) and an MCP Server. — [ATTOM 2025 Year-End report](https://www.attomdata.com/news/most-recent/2025-year-end-foreclosure-market-report/); [ATTOM Foreclosure Data page](https://www.attomdata.com/data/foreclosure-data/)
- 2026 trend: Q1 2026 REOs were 14,020 (+45% YoY) ([ATTOM Q1 2026](https://www.attomdata.com/news/market-trends/foreclosures/q1-and-march-2026-foreclosure-market-report/)). For 1H 2026: 227,548 properties with filings (+21% YoY), 27,983 REOs (+33% YoY but 26% below 1H 2020), and 563 average days to foreclose in Q2 2026. Texas (3,322 REOs) and California (2,644) led. — [ATTOM 2026 Mid-Year report](https://www.attomdata.com/news/market-trends/foreclosures/2026-mid-year-foreclosure-market-report/) (search snippet); [HousingWire](https://www.housingwire.com/articles/us-foreclosures-rise-2026-midyear-attom-report/)
- Foreclosure data fields: NOD and Lis Pendens; Notice of Trustee's Sale and Notice of Foreclosure Sale; auction dates; opening bids ("typically tied to the outstanding loan amount, interest, and fees"); trustee details; foreclosure amounts; servicer and foreclosing lender; recording dates; HOA foreclosures; and REO, defined as properties repossessed "when no third party buys them at auction". There is no explicit auction-outcome field. The data is collected through "local data collectors". Named buyers: portals, mortgage originators, insurers, direct marketers (investors, agents, attorneys, credit-repair firms), government agencies and institutional investors. No price is listed ("Contact ATTOM"). — [ATTOM Foreclosure Data](https://www.attomdata.com/data/foreclosure-data/)
- Pricing: ATTOM's pricing page says Basic Property API plans start at **$500/month**, and premium pricing is by quote ([ATTOM API pricing](https://www.attomdata.com/solutions/delivery/property-data-api/pricing/), search snippet). A 30-day free API trial is offered ([ATTOM support](https://support.attomdata.com/articles/9704145040-api-pricing-trial-extensions-and-paid-plans)). Distribution-partner pricing "varies based on data type, usage, geographic coverage, and frequency of updates" ([ATTOM distribution partners](https://www.attomdata.com/partnerships/distribution-partner/), search snippet).

**Auction.com (largest US foreclosure/REO auction marketplace)**
- Ownership: Auction.com sold a 50% stake to Stone Point Capital in 2008 through its $2.25bn Trident IV fund. In 2017, Thomas H. Lee Partners bought the company (then named Ten-X) for more than $1bn in "a majority recapitalization"; Stone Point, CapitalG (formerly Google Capital) and management kept minority stakes. Founded in 2007, it had sold more than 300,000 properties for more than $50bn cumulatively as of 2017. — [OC Business Journal](https://www.ocbj.com/finance/real-estate-seller-sold-1b-plus/); [The Real Deal, Aug 2017](https://therealdeal.com/2017/08/04/auction-giant-ten-x-to-sell-to-private-equity-firm-for-more-than-1b)
- Scale (Q2 2026): "more than 10,000 properties were brought to foreclosure auction in the second quarter of 2026 on the Auction.com platform, which accounts for about 40% of all foreclosure auctions nationwide". "Nearly 5,000 of those properties were sold to third-party buyers". This was Auction.com-authored sponsored content (4 Aug 2026). — [HousingWire sponsored, Auction.com](https://www.housingwire.com/articles/foreclosure-auction-affordable-supply/)
- **Sales-rate definition:** "percentage of properties brought to foreclosure auction that sell to third-party buyers" ([HousingWire sponsored](https://www.housingwire.com/articles/foreclosure-auction-affordable-supply/)). Auction.com also reports a **completion rate**: the share of properties scheduled for auction that completed foreclosure, either sold to a third party or reverted to the lender as REO. Auction.com describes outcomes where bids do not exceed the lender's credit bid as "reverted to beneficiary" (the property is retained by the lender). — [Auction.com Auction Market Dispatch](https://www.auction.com/lp/auction-market-dispatch) (search snippet; the page did not render for verification); [Auction.com Foreclosure 101 webinar](https://www.auction.com/lp/learn-how-to-win-foreclosure-auctions/)
- **Q3 2026 Dispatch (23 Oct 2026):** foreclosure-auction sales rate **45.5%** (−5% QoQ, flat YoY, 8% above the Q1 2020 benchmark). Completed foreclosure auctions +25% YoY. Buyers paid on average **65.3% of estimated retail market value** (66.8% in Q2, 64.5% a year earlier). REO auction volume +18% YoY and REO sales rate +29% YoY. REO reserve pricing was 74.9% of value (77.1% a year earlier). — [HousingWire (automated), Q3 2026](https://www.housingwire.com/articles/foreclosure-auctions-up-25-in-the-past-year-hit-a-post-pandemic-peak/)
- **Q2 2026 Dispatch:**
  - Volumes: completed auctions were 66% of Q1 2020 levels (+23% YoY) and scheduled auctions 71% (+13% YoY).
  - Sales rates: the foreclosure sales rate was 114% of the Q1 2020 benchmark. The REO auction sales rate rose 43% YoY to 95% of the pre-pandemic level.
  - Pricing and bid metrics: buyers paid 66.5% of estimated value (REO auctions: 65%). The average credit-bid-to-market-value ratio fell 3% QoQ, and the REO reserve-to-value ratio fell 6% YoY.
  - Loan mix: completed FHA auctions were 95% of the pre-pandemic level (+47% YoY), and loans originated in 2022 or later made up 45% of completed auctions.
  — [HousingWire Q2 2026](https://www.housingwire.com/articles/q2-2026-foreclosure-auctions-fha/). Q2 2026 credit-bid-to-value national average: 63.8% ([HousingWire sponsored](https://www.housingwire.com/articles/foreclosure-auction-affordable-supply/)).
- Auction.com also publishes a lender-facing "Seller Strategy Report". The 2016–2026 edition headline: foreclosure sales generated **$1.2bn in surplus funds** for homeowners since 2016, and "online auctions reduce REO holding times 52 percent". — [AAPL summary of Auction.com Seller Strategy Report](https://aaplonline.com/articles/market-trends/foreclosure-sales-have-generated-1-2-billion-in-surplus-funds-for-distressed-homeowners-since-2016-according-to-auction-com-seller-strategy-report/) (headline only; date not confirmed)
- Buyer's premium: generally 5% of the winning bid or $2,500, whichever is greater, payable only by the winner; some properties carry no premium. — [Auction.com webinar page](https://www.auction.com/lp/learn-how-to-win-foreclosure-auctions/) (search snippet); [BiggerPockets thread](https://www.biggerpockets.com/forums/41/topics/757330-auctioncom-earnest-money-buyer-premium-5)

**Xome (Mr. Cooper → Rocket Companies)**
- Xome is an indirect wholly owned subsidiary of Mr. Cooper Group. Rocket Companies agreed to acquire all of Mr. Cooper, including Xome (2025). Xome now describes itself as "a proud member of the Rocket Companies (NYSE: RKT) family of brands". — [Mr. Cooper SEC Form 425](https://www.sec.gov/Archives/edgar/data/933136/000119312525068946/d890918d425.htm); [Xome LinkedIn](https://linkedin.com/company/xome)
- Buyer's premium: typically 5% of the winning bid or $2,500, whichever is greater (redemption auctions, per Xome FAQ). Sellers pay no commission. An "xBid" product lets investors bid remotely on county foreclosure sales. — [Xome FAQ](https://www.xome.com/faq); [Clever review](https://listwithclever.com/real-estate-blog/xome-reviews-how-it-works-alternatives-to-consider/)

**Hubzu (Altisource Portfolio Solutions, NASDAQ: ASPS)**
- Hubzu sits in Altisource's Marketplace business. Altisource's 2025 service revenue was $161.3M, and the segment containing Hubzu earned about $126M (Hubzu itself is not broken out). Hubzu's foreclosure-auction and REO inventory rose 137% from 30 Sep 2025 to about 13,500 assets by mid-Feb 2026 after two new client agreements; management calls it a "higher-margin" unit. 2026 revenue guidance: $165–185M. — [Altisource Q4 2025 call transcript (Motley Fool)](https://www.fool.com/earnings/call-transcripts/2026/03/04/altisource-asps-q4-2025-earnings-call-transcript/)
- Buyer's premium is typically 5% of the bid, plus a technology fee (third-party review; no Hubzu fee schedule found). — [Real Estate Witch Hubzu review](https://www.realestatewitch.com/?p=116749)

**Bid4Assets (Liquidity Services, NASDAQ: LQDT)**
- Liquidity Services acquired 100% of Bid4Assets (2021). Bid4Assets is an online marketplace for government real estate: county tax-foreclosure sales and sheriff's sales. — [PYMNTS 2021](https://www.pymnts.com/partnerships/2021/liquidity-services-buys-government-real-estate-platform-bid4assets/)
- It has sold more than 150,000 properties for more than $1bn and run tax sales for 100+ counties and cities. It ran the first internet tax sale (Kern County, CA, Sept 2000) and Pennsylvania's first internet sheriff sale (Montgomery County, Oct 2020). It signed a Philadelphia Sheriff partnership in Aug 2025. — [Wikipedia: Bid4Assets](https://en.wikipedia.org/wiki/Bid4Assets); [Pike County release via Yahoo](https://sg.finance.yahoo.com/news/pike-county-sheriffs-office-conducting-123000517.html)

**RealtyBid**
- Fees fall on the buyer and are "generally in line with other auction websites". In Sept 2009 it auctioned 1,500 foreclosures valued at $142M in one month. No current ownership or volume found. — [Clever RealtyBid review](https://listwithclever.com/reviews/realtybid-review/); [RISMedia 2009](https://www.rismedia.com/2009/09/03/realtybid-com-to-auction-1500-foreclosures-valued-at-142-million-in-september/)
- Industry buyer-premium norms vary: Zillow says premiums typically add 5–10% ([Zillow](https://www.zillow.com/learn/buying-at-a-foreclosure-auction/)), and Redfin says "often around 10%" ([Redfin](https://www.redfin.com/blog/real-estate-auctions/)).

**Foreclosure.com (consumer subscription listings)**
- Price: $39.80/month after a 7-day trial ([Gerald guide, 2026](https://joingerald.com/learn/saving--investing/foreclosure-com-review-guide)). The price was the same $39.80 in 2009 ([Inman 2009](https://www.inman.com/news/2009/05/27/product-review-foreclosurecom-0)), and the App Store subscription is $39.99 ([App Store](https://apps.apple.com/us/app/id820966349)).
- Listings: claims 1M–1.8M foreclosure, pre-foreclosure, bankruptcy and tax-lien listings (company claims; the figures vary by source). In 2009, agents could pay $20/month per ZIP code for advertising. — [Inman 2009](https://www.inman.com/news/2009/05/27/product-review-foreclosurecom-0)

**PropertyRadar / ForeclosureRadar (trustee-sale outcome tracking)**
- Current PropertyRadar plans (Dec 2026):
  - Solo: $119/mo, or $99/mo billed annually.
  - Team: $249/mo, or $199/mo annually.
  - Business: $599/mo, or $549/mo annually.
  - Limits: monitored properties of 10k/25k/50k, monthly exports of 10k/25k/50k, and phone and email contact appends of 250/500/2,500.
  - All plans include property alerts, marketing automation, direct mail and transaction history. API access comes with Team and above.
  — [PropertyRadar pricing](https://www.propertyradar.com/pricing)
- Trustee Sale Tracking is sold as an add-on "starting at $40/County" (one, two, three or all counties) ([PropertyRadar pricing](https://www.propertyradar.com/pricing), search snippet; this did not appear when the page was fetched, so it may have changed). The ForeclosureRadar page shows monthly plans of $49–$119 ([ForeclosureRadar](https://propertyradar.com/foreclosureradar), search snippet).
- Coverage and cadence: trustee-sale tracking covers 8 states (AZ, CA, CO, ID, NV, OR, UT, WA). Another help article lists only 5 states, which conflicts. Update cadence: "Today's Sales – Every 15 minutes; Tomorrow's Sales – Every hour; Upcoming Sales Next 3 Weeks – Daily; … Past Sales – The morning after, daily for 3 days, then upon receipt of the trustee's deed." Foreclosure search through "Discover" covers all 50 states. — [PropertyRadar Help](https://help.propertyradar.com/en/articles/4642188-are-trustee-sales-and-auctions-tracked-in-all-states)
- PropertyRadar says it reports sales "the day the sale occurs – weeks before the deed is recorded", including postponements, cancellations and "drop bids" (reductions in the opening bid), with the latest opening bids every 15 minutes. — [ForeclosureRadar page](https://propertyradar.com/foreclosureradar) (search snippet)

**Zillow and the scraper ecosystem**
- In 2012 Zillow added about 1.2M foreclosed and pre-foreclosure homes sourced from public records ([TechCrunch](https://techcrunch.com/?p=683100)). It obtains that data from third-party providers it is contractually barred from naming ([Inman 2012](https://inman.com/2012/10/24/zillow-outs-175-million-homes-in-foreclosure-or-reo)). Foreclosures are now surfaced through a "Pre-Market" filter ([Zillow](https://www.zillow.com/foreclosures/buyer/finding-foreclosures/)).
- Ready-made scrapers sell Zillow foreclosure, pre-foreclosure and auction data and Bid4Assets listings on Apify. One vendor warns that auction dates can be stale and should be checked against trustee or sheriff sites. — [Apify Zillow foreclosure scraper](https://apify.com/memo23/zillow-foreclosure-scraper); [Apify Bid4Assets scraper](https://apify.com/crawlerbros/bid4assets-scraper)

### Inferences
- In the US, the dataset of **auction outcomes** (sold to third party vs reverted to beneficiary, postponed, cancelled, opening-bid "drops") was built in two ways:
  - **Platform exhaust:** Auction.com sees about 40% of auctions directly.
  - **Labour-intensive local monitoring:** PropertyRadar polls trustees and auctions on sale day, then reconciles against the recorded trustee's deed weeks later.
  
  Public-record vendors (ATTOM) mainly see notices and deeds, so they report REO counts rather than sale rates. The Indian equivalent is bank e-auction notices (SARFAESI) and their later results or re-auction notices.
- Auction.com's key metrics are natural templates for an Indian product: sales rate, completion rate, credit-bid or reserve as a % of market value, price paid as a % of market value, and volume indexed to a pre-pandemic baseline. In India the equivalents would be the reserve price as a % of estimated market value, the reserve cut between rounds, and the share of auctions that fail.
- Monetisation tiers observed:
  - Consumer listings at about $40/month (Foreclosure.com).
  - Investor workflow SaaS at $99–$599/month, with per-county outcome tracking as an add-on (PropertyRadar).
  - Enterprise API and bulk licences from $500/month up to custom contracts (ATTOM).
  - Marketplaces paid by a buyer premium of about 5%, with a $2,500 floor (Auction.com, Xome, Hubzu).
  
  Data-only players monetise mainly the investor and marketer segment. Marketplaces publish data as marketing and lender-acquisition content.

### Gaps
- Auction.com's revenue, seller-side fees and current ownership (after 2017) were not found. The Ten-X commercial unit's later sale is not verified here.
- ATTOM revenue, ownership and foreclosure-specific pricing are not public. The ATTOM/RealtyTrac brand history (when ATTOM absorbed RealtyTrac) was not re-verified in this pass.
- RealtyBid's current owner and volumes were not found.
- No published national "reverted to beneficiary" percentage was found apart from Auction.com's sales rate (its complement, roughly 54.5% in Q3 2026, mixes REO reverts with other non-sales, so it is not a pure revert rate).
- No named "Foreclosure Pulse"-type county-scraper startup was found with pricing or scale. Only generic Apify scrapers and PropertyRadar surfaced.
- How Zillow currently sources foreclosure data (2024–26) is unconfirmed.

## 2. United Kingdom: Essential Information Group (EIG), Allsop, Auction House, Savills

### Takeaway
EIG is the closest foreign analogue to a cross-platform "auction outcome" database. It aggregates catalogues from 400+ UK auction houses, holds 850,000+ properties with results back to 1991, and records for each lot whether it sold, at what price, or its "available at" price if unsold. It sells this as a subscription ("Auction Insight") to investors and auctioneers, and publishes monthly lots-offered/sold/percent-sold statistics (about 70% sold in late 2025) that the trade press and the Bank of England/HMRC use. It also sells auctioneers catalogue, website, legal-pack hosting and online-auction software, a two-sided model. The large auction houses (Allsop, Savills) publish their own lot counts and success rates (about 78–90%) as marketing.

### Cited Findings
- EIG calls itself "the only website in the UK providing you with information on every property coming to auction". It works with "over 400 different auction houses", holds "details on over 850,000 properties", and adds "Over 38,000 lots … each year worth in excess of £4.7 billion". Its reports go to auctioneers, the media, the **Bank of England and HMRC**. — [EIG company page](https://www.eigpropertyauctions.co.uk/about/company)
- Auctioneer-side services: catalogue creation, website design and hosting, legal-pack hosting, live online broadcasting, and "eBay-style" online auctions. — [EIG company page](https://www.eigpropertyauctions.co.uk/about/company)
- History: EIG rebranded from Faxwise in 1996 and partnered with Estates Gazette in 1995 ([EIG history](https://www.eigpropertyauctions.co.uk/about/history), search snippet). "EIG is the only website with auction results dating back to 1991!" ([EIG blog](https://www.eigpropertyauctions.co.uk/news/blog/why-it-so-important-use-eig-search-whether-property-has-been-auction)). The subscription service was renamed "Auction Insight" in 2018 ([EIG announcement](https://www.eigpropertyauctions.co.uk/news/industry/eig-announces-auction-insight)). No acquisition of EIG was found.
- Per-lot outcome and history: the service shows "whether a lot sold, and if so for how much, and if it didn't sell what the 'available at' price is". Users look especially at "unsold lots, or lots being offered for the second or third time at auction". One user reported paying about £200 for a few months (anecdotal, older post). — [EIG / Property Tribes post](https://www.eigpropertyauctions.co.uk/news/blog/property-tribes-eig-worked)
- EIG's own pitch for auction history says repeat auctions reveal valuation trends. A property that failed earlier may mean a seller is "more open to a deal" or to a lower reserve, and earlier failures can flag legal or title problems. — [EIG blog](https://www.eigpropertyauctions.co.uk/news/blog/why-it-so-important-use-eig-search-whether-property-has-been-auction)
- Data terms forbid subscribers from using EIG data "in connection with any subscription based service" without permission, which protects against resale. — [EIG T&Cs](https://eigpropertyauctions.co.uk/legal/terms-conditions) (search snippet)
- Market statistics:
  - Dec 2025: 3,948 lots offered, 2,771 sold, **70.2%** sold. Sept 2025: 71.4%; Nov 2025: 67.6%. — [EIG Dec 2025 newsletter](https://www.eigpropertyauctions.co.uk/news/newsletter/2025/december); [EIG newsletters](https://www.eigpropertyauctions.co.uk/news/newsletters) (search snippets)
  - A Jan–Dec 2025 table shows 4,730 lots offered, 3,293 sold, 69.6% (vs 69.4%). These counts look like a sub-segment, not the whole UK market (EIG adds 38,000+ lots a year), so the label is unverified. — [EIG Jan 2026 newsletter](https://www.eigpropertyauctions.co.uk/news/newsletter/2026/january) (search snippet)
  - EIG's director: "A record number of lots were brought to market, and sales volumes reached their highest level to date" (2025). — [The Negotiator](https://thenegotiator.co.uk/news/auctions-news/accelerated-auction-activity-marks-strong-end-to-2025/)
- EIG "Property Auction Insights" report (Q2 2025 edition, 2024 data):
  - By method: online 52%, livestream 37%, in-room 11%.
  - By contract: unconditional 75%, conditional 25%.
  - Trend: in-room sales fell from more than 25,000 (2015) to just over 4,000 (2020). Online sales reached nearly 20,000 in 2024. Conditional sales rose from about 2,000 (2015) to more than 9,000 (2024).
  
  The report includes regional charts of sales, yields and average price. — [EIG Property Auction Insights Q2 2025](https://www.eigpropertyauctions.co.uk/news/pad/2025/q2)
- Allsop (auction house): 2025 totals of £903M raised, 2,313 lots sold, 85% average success rate and 201 lots above £1M (company-reported) ([Allsop Auction Outlook 2026](https://publications.allsop.co.uk/commercial/auction-outlook-2026/the-uks-no1), search snippet).
  - Commercial, to Nov 2025: £305.8m from 462 lots at 85% success ([Property Reporter](https://www.propertyreporter.co.uk/allsop-raises-318m-at-november-commercial-auction.html)).
  - Residential: July 2025, 184 lots at 80% ([Property Reporter](https://www.propertyreporter.co.uk/allsop-raises-45m-in-july-residential-auction.html)); Nov 2025, £54m from 160 lots at 78% ([Property Reporter](https://www.propertyreporter.co.uk/allsop-raises-54m-at-penultimate-residential-auction-of-2025.html)).
- 2026 (to date): Allsop commercial £286m from 376 lots at 90% success (vs £269m, 401 lots, 83% a year earlier). Savills raised more than £470M from 1,591 lots in 1H 2026. — [The JC auction round-up 2026](https://www.thejc.com/life/property-news-auction-round-up-2026-vny3gxwb) (search snippet; attribution not re-verified)

### Inferences
- EIG shows that a neutral aggregator can sell **lot-level history across auctioneers**: prior appearances, guide prices, sold or unsold, and the post-auction "available at" price. This is essentially the "re-auction tracking" an Indian product would build across banks and e-auction portals.
- EIG's two-sided model (data subscriptions for buyers, plus catalogue, hosting and online-auction software for auctioneers) gives it a privileged feed of catalogues. In India the parallel would be offering banks or e-auction service providers tools in exchange for structured data.
- Being cited monthly by trade press and used by the central bank and tax authority gives the brand authority. A monthly "Indian bank auction index" with sale rate, reserve cuts and volumes could do the same.
- UK success rates (70% market-wide, 78–90% at top houses) are far above Asian bank and judicial auction sale rates (Singapore about 5%, China about 23% clearance). India is probably closer to the Asian pattern, so "unsold, re-listed, reserve cut" tracking matters more there.

### Gaps
- EIG's current subscription prices, revenue, ownership and data-feed/API offering were not found.
- Auction House UK (the franchise network) and its analytics offering were not researched.
- Savills' 2025 success rates were not found.
- The exact scope of EIG's annual 4,730/3,293 table is unclear.

## 3. China: Alibaba (Taobao/Ali Paimai) and JD judicial auctions

### Takeaway
China has the largest and most rule-bound repeated-auction system. Under the Supreme People's Court's 2016 rules:
- The first-auction starting price must be at least 70% of appraisal.
- If no one bids, the property must be re-auctioned within 30 days at a cut of no more than 20%.
- If the second auction fails, it may move to a 60-day "sale by sale" (变卖) on the same platform.
- Platforms must keep electronic data for at least 10 years.

Volumes are huge: in 2025, 719,000 listed items, 169,000 sold, ¥253.6bn. Failure is the norm: China Index Academy (中指研究院) reports a 23.5% clearance rate by item in 2025 and 13.1% success per auction session in Jan–Aug 2025. The **second auction (二拍) is now the main clearing round** (46.9% of 2025 sales), as buyers deliberately wait for the first round to fail. The data business on top is led by real-estate research houses: China Index Academy, part of the Fang/SouFun group, monitors 355 cities, and CRIC (克而瑞) publishes monthly reports. Both publish clearance rate, per-session success, round mix, discount to appraisal and days-to-sale.

### Cited Findings
- **Rules (法释〔2016〕18号, effective 1 Jan 2017).** Source: [SPC regulation text](https://www.court.gov.cn/fabu/xiangqing/24391.html).
  - Art. 10: "起拍价不得低于评估价或者市价的百分之七十" (the starting price may not be below 70% of appraisal or market price).
  - Art. 12: real estate must be publicly announced 30 days before the auction.
  - Art. 17: the deposit is 5–20% of the starting price.
  - Art. 20: bidding lasts at least 24 hours, with a 5-minute extension after any bid in the final 5 minutes.
  - Art. 22: the platform must publish the transaction confirmation with the buyer's real identity.
  - Art. 26: if no one bids, the auction fails (流拍). It must be re-auctioned within 30 days on the same platform, with 15 days' notice for real estate. "再次拍卖的起拍价降价幅度不得超过前次起拍价的百分之二十" (the re-auction starting price may be cut by no more than 20%). If the re-auction also fails, the property "可以依法在同一网络司法拍卖平台变卖" (may be sold by sale on the same platform).
  - Art. 29: platforms must keep auction electronic data for at least 10 years.
  - There is no general obligation to publish aggregate results.
- **2025 full year (China Index Academy, via Beijing News, 20 Jan 2026):**
  - Listings and sales: 71.9万 items listed (−6.6%) and 16.9万 sold (−4.4%), worth ¥2,536.2亿 (−23.6%).
  - **Clearance rate 23.5%** (sold ÷ items whose auctions closed). Average price ¥4,653/m² (−12.7%).
  - **Price-to-appraisal ratio 74.1%** (成交价/评估价).
  - By round: **二拍 7.9万 sold = 46.9% of volume** and 一拍 6.6万 = 38.9%. 二拍 average price ¥4,322/m² vs 一拍 ¥6,223/m².
  - Residential: 11.3万 units, ¥1,315.8亿, 51.9% of value.
  - Cities: Shenzhen clearance 63.9% with a 93.8% price-to-appraisal ratio; Beijing clearance 42.2%.
  - Analysts say buyers "wait for first auctions to fail, then bid in second auctions" for a safety margin.
  
  — [Beijing News / 中指研究院](https://www.bjnews.com.cn/detail/1768916489169552.html)
- **Jan–Aug 2025 (China Index Academy, 355 cities):**
  - Volume: 48.5万 listed and 10.7万 sold. Clearance 21.9% (21.6% in 2024).
  - Sessions: **82万 auction sessions (拍次), with per-session success of 13.1%**. On average a sale needs **1.94 sessions** and about **62 days**.
  - Clearance by tier: tier-1 cities 48.6%, tier-2 40.6%, tier-3/4 26.7%.
  - Residential sales by round: 一拍 41.5%, 二拍 48.4%, 变卖 8.7%, re-listed/other 1.3%.
  - Shanghai residential price-to-appraisal: 一拍 83.1% vs 二拍 71.3%. Shanghai per-session success 30.9%.
  
  — [36Kr / 中指研究院](https://www.36kr.com/p/3470173845739137)
- CRIC (克而瑞) monthly: Sept 2025 supply 4.2万 units, 5,033 sold, 19.3% sale rate. Oct 2025 average sale rate 21%. — [Tencent News / 克而瑞 monthly report](https://news.qq.com/rain/a/20251113A0510J00) (search snippet)
- Academic: Xu et al. (Journal of Real Estate Finance and Economics) found "over 65% of the listed units were sold on the Taobao platform" during 2017–2019. This is higher than 2025 clearance rates, plausibly because of the property downturn and differing definitions. — [Springer s11146-022-09924-x](https://link.springer.com/article/10.1007/s11146-022-09924-x) (search snippet; paywalled)
- Other studies: the Shanghai judicial-auction discount is about 14% (Qu & Huang 2024, as cited), and the Bu, Shen & Guo Shanghai paper finds a 16.2% discount after a policy change ([Tsinghua PBCSF paper](https://www.pbcsf.tsinghua.edu.cn/__local/D/0E/24/9BFC95203F33C7906729FA865E6_A317DF76_BFCF6.pdf), search snippet). An AEA 2024 paper covers all Chinese liquidation auctions from 2017–2022 by asset class ([AEA 2024](https://www.aeaweb.org/conference/2024/program/paper/h7H3FR2B), search snippet; the "81% for real estate" figure is ambiguous and may be a price ratio rather than a discount).
- Examples of round cuts:
  - Jia Yueting's ¥3.29bn property failed on Taobao. A lawyer said the second auction's opening bid should drop no more than 20%. — [Yicai Global](https://www.yicaiglobal.com/news/buyers-snub-usd480-million-of-jia-yueting-property-at-auction)
  - NETA Auto's Nanning equipment: the first auction had no bidders, and the second started about 20% lower. — [36Kr EU](https://eu.36kr.com/en/p/3926313568417926)
  - Four Shenzhen Stock Exchange trading seats were cut from ¥600,000 to ¥295,500 and failed a **ninth** time. — [Ground News](https://ground.news/article/shenzhen-stock-exchanges-50-off-auction-of-trading-seats-failed-to-attract-buyers-nine-times-of-auction-failure)
- Scale history:
  - 2014: more than 500 courts on Taobao's judicial platform ([CNN 2014](https://money.cnn.com/2014/11/03/technology/alibaba-taobao-corruption-auction/index.html)).
  - 2017: more than 2,000 courts in 30 provinces ([TechNode 2017](https://technode.com/2017/06/13/young-men-are-driving-the-boom-in-chinas-online-auction-market/)).
  - 2019: 566,000 items auctioned for about ¥1.3 trillion cumulative turnover on the Taobao judicial platform ([China Daily 2019](https://global.chinadaily.com.cn/a/201912/26/WS5e0411dda310cf3e35580b5c_2.html)).
  - Alibaba was estimated to handle more than half of China's judicial auctions (undated) ([Bloomberg via Yahoo](https://ca.finance.yahoo.com/news/online-property-sales-booming-china-210000566.html)).
  - In 2026 a Shenzhen Futian luxury home sold for ¥33.6M after 35 bidding rounds on Alibaba's platform ([Yicai Global](https://www.yicaiglobal.com/news/luxury-homes-above-usd15-million-are-new-hotspot-of-chinese-judicial-auction-market)).
  - JD: judicial-auction transaction count up more than 22% YoY in the 11.11 2026 period, and a Shenzhen villa sold for more than ¥3.64亿 on JD's asset platform in Oct 2025 ([Tiger Brokers news](https://www.itiger.com/hans/news/1128814772), search snippet).

### Inferences
- China's fixed, statutory step-down (≥70% of appraisal, then at most −20%, then 变卖) makes **"discount-by-round" analytics** both predictable and valuable. Buyers explicitly time entry to the 二拍. Indian bank auctions have discretionary reserve cuts on re-auction (not covered here), but the same buyer behaviour (waiting for re-auction) is likely. A product that predicts the next reserve and the probability of sale per round is directly analogous.
- China's key metrics are clean templates for an Indian dashboard: **clearance by item vs success per session, sessions per sale, days to sale, round mix of sales, and price-to-appraisal (or reserve) by round**.
- The research houses built their datasets by systematically monitoring platform listings (Ali, JD and others) across 355 cities. The regulation does not require aggregate result publication, so the value lies in scraping and linking repeated sessions of the same asset into one item history.

### Gaps
- Ali vs JD market shares for 2024–2026 were not found.
- Pricing and business models of the Chinese data or service firms (China Index Academy's subscription products, CRIC, and judicial-auction service intermediaries offering due diligence, loans and proxy bidding) were not found.
- The full text of the Xu et al. paper (methodology for linking repeat auctions) was paywalled.
- Whether the SPC changed the rules or created a unified platform in 2025–2026 was not checked.

## 4. Other markets: Malaysia, Singapore, Spain, Italy, Brazil

### Takeaway
Most bank and judicial auction systems abroad share India's structure: a reserve price, a failed round, a re-auction at a lower floor, and eventually reversion to the creditor. In each, the data products that emerged track the round number and reserve step-downs:
- **Malaysia:** lelong reserves typically fall about 10% per failed round. Portals such as AuctionGuru, AuctionData and LelongTips compile counts and repeat-case statistics because the official property data agency (NAPIC) does not separate auctions.
- **Singapore:** Knight Frank publishes quarterly auction market updates. Mortgagee-sale auction success rates are only about 3–7% (10-year average 5.1%).
- **Spain:** a failed auction ("subasta desierta") lets the creditor take the asset at 70% (main home) or 50% of auction value, a statutory "revert to bank" price.
- **Italy:** about 70k properties went to judicial auction in 2025, with minimum offers about 75% of the base price. Private observatories (RINA Prime, Berry Brick) publish volume reports.
- **Brazil:** law fixes a two-auction sequence (first at appraisal, second at the debt amount, floored at 50% of appraisal). Aggregators such as Leilão Imóvel publish bids-per-property and discount data.

### Cited Findings
**Malaysia**
- Reserve prices for relisted lelong properties are "commonly reduced by around 10% for the next round". Bidders "deliberately wait for the subsequent auction so that they can bid at a lower price". — [list.my guide](https://list.my/learn/property-auction-lelong-malaysia); [The Sun](https://thesun.my/news/malaysia-news/making-auction-viable-option-to-sell-foreclosed-properties-during-covid-19-pandemic-bl6148003/)
- Reductions are not guaranteed: some properties drop only 5–10%, and in prime areas the reserve can rise with land values. — [PropertyGenie](https://www.propertygenie.com.my/insider-guide/what-is-auction-reserve-price-and-its-impact-on-lelong-property-malaysia-buyers-oguDAwmjsiY79zJuVsuP7)
- Court auctions run on e-Lelong (elelong.kehakiman.gov.my), Malaysia's first real-time online public auction system for immovable property in court. Banks also run their own (e.g., Maybank Proclamation of Sale PDFs). — [list.my](https://list.my/learn/property-auction-lelong-malaysia); [Maybank proclamation](https://www.maybank2u.com.my/iwov-resources/pdf/personal/auction/2026/prop-auction0726-quah.pdf)
- 2017 data compiled by private portals (The Edge, Apr 2018):
  - AuctionGuru.com.my: 28,262 cases worth RM12.2bn nationwide.
  - AuctionData.com.my: RM9.46bn (2017) vs RM8.8bn (2016).
  - **833 of 1,367 commercial auctions in 1H2017 were repeat cases** (VPC Alliance).
  - Reserve cuts are "typically 10% at the discretion of banks or courts until the property sells". Larger units usually sell "from the third auction onward".
  
  — [The Edge Malaysia, "More properties, fewer bidders"](https://theedgemalaysia.com/article/cover-story-more-properties-fewer-bidders)
- LelongTips data: about 2,840 auctions/month in Jan–Aug 2022 vs 1,690/month in 2021. The 2019 peak was 3,249/month. — [iProperty guide](https://www.iproperty.com.my/guides/buying-an-auction-property-in-malaysia-what-are-the-hidden-costs-81753) (search snippet)
- NAPIC does not separate auction data, so official auction counts are unknown (May 2026). — [The Star, "Auction market rising"](https://www.thestar.com.my/business/business-news/2026/05/31/auction-market-rising) (search snippet)
- Deposit is typically 5–10% of the reserve, with the balance due in 90–120 days. "Experienced investors track repeat auction rounds" and enter when prices fall (Dec 2026). — [The Star, Dec 2026](https://www.thestar.com.my/business/business-news/2026/12/06/so-you-want-an-auction-property)

**Singapore**
- 2025: mortgagee-sale listings rose 82.5% to 312. 25 properties sold at auction ($68M), and the success rate was **4.8%** (3.6% in 2024). A conflicting report gives 333 listings, 24 sold and a 4.5% success rate. — [EdgeProp SG](https://www.edgeprop.sg/property-news/mortgagee-sales-surge-825-2025-—-will-they-continue-dominate-auctions-year)
- Q3 2025: 9 sold, a 6.8% success rate ([EdgeProp SG](https://www.edgeprop.sg/property-news/auction-listings-climb-10-q-o-q-3q2025-amid-easing-interest-rates-knight-frank); [Knight Frank Q3 2025 PDF](https://content.knightfrank.com/research/581/documents/en/singapore-auction-market-update-q3-2025-12492.pdf)). Q1 2026: 148 listings, 5 sold, 3.4%. The 10-year average success rate is 5.1% (Knight Frank). — [EdgeProp SG Q1 2026](https://www.edgeprop.sg/property-news/mortgagee-sale-auction-listings-jump-288-q-o-q-1q2026-set-climb-further-knight-frank)

**Spain**
- LEC art. 671: after a "subasta desierta" (auction with no bidders), the creditor may take the property at **70%** of auction value if it is the debtor's main home (60% is contested where the debt is lower), or at **50%** for other property. — [BOE resolution, Jan 2026](https://www.boe.es/boe/dias/2026/01/05/pdfs/BOE-A-2026-292.pdf); [DGRN resolution, Oct 2016 (vLex)](https://vlex.es/vid/resolucion-21-octubre-2016-653454749)
- The BOE Portal de Subastas centralises judicial and administrative auctions (99.99% uptime target met in 2025) ([BOE carta de servicios 2025](https://boe.es/transparencia/documentos/cumplimiento_carta_servicios_2025.pdf)). Regional and local tax-collection auction procedures grew from 443 (2024) to 641 (2025) ([Law&Trends](https://www.lawandtrends.com/noticias/civil/las-subastas-judiciales-crecen-con-fuerza-en-espana-durante-2025-1.html)). No aggregate "desierta" rate was found.

**Italy**
- RINA Prime study centre (2025, published Jan 2026): about 70,000 properties at auction worth more than €11bn. Enforcement procedures: 55,018 lots (−2.2%), base price above €7bn, minimum offers about €5.3bn (**about 75% of base**), with cumulative value erosion above €10bn from repeated sale attempts. 32.89% of lots come from files opened before 2020. Inputs: "RINA Prime Ares 2.0" big data plus Ministry of Justice data. — [AziendaBanca](https://www.aziendabanca.it/notizie/banche/italia-aste-immobiliari-in-frenata-nel-2025)
- Berry Brick observatory: 58,223 judicial auctions in 1H 2025 vs 69,237 in 1H 2024, and 80,416 in 9M 2025 vs 90,345. — [Delle Vittorie](https://m.dellevittorie.it/aste-immobiliari-andamento-primo-semestre-2025/) (search snippet). Italian auctions fell a further 15.2% in 9M 2026 ([ItaliaOggi](https://www.italiaoggi.it/diritto-e-fisco/giustizia/aste-immobiliari-nei-primi-nove-mesi-del-2026-una-flessione-del-15-2-r04wl1v5), headline only).

**Brazil**
- Lei 14.711/2023 (Marco Legal das Garantias) amended Lei 9.514 art. 27. The second extrajudicial auction accepts the highest bid at or above the full secured debt. If there is none, the creditor may accept a bid of at least **50% of appraised value**. STJ (Tema 1.095) bars "preço vil" below 50%. — [Migalhas](https://www.migalhas.com.br/depeso/465277/preco-vil-em-leiloes-na-segunda-praca-limites-a-arrematacao); [Lei 14.711 (Planalto)](https://planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14711.htm)
- Market (Portas, Feb 2026):
  - Auction offers grew more than 35% in the first three quarters of 2025 (Bayti).
  - Extrajudicial auctions are about 70% of the market (André Figueiredo, founder of the aggregator **Leilão Imóvel** and of Aukit).
  - Leilão Imóvel data: average discounts up to 27%, **11.3 bids per property**, and about 70% of winners buying for own use.
  - Caixa accounts for about 70% of properties offered.
  
  — [Portas](https://portas.com.br/noticias/leiloes-de-imoveis-crescem-com-seguranca-juridica/)
- Caixa held 63 extrajudicial auctions covering 35,566 properties in Jan–Aug 2025 (+12.9% YoY). — [TNH1](https://www.tnh1.com.br/noticia/nid/com-juros-altos-cresce-numero-de-imoveis-em-leilao-no-brasil-saiba-como-reivindicar-reparacao-financeira/) (search snippet)

### Inferences
- Statutory step-down sequences are common: Malaysia about −10% per round; China ≥70% of appraisal then −20%; Brazil appraisal, then debt, then a 50% floor; Spain 70%/50% creditor takeover; Italy a 75% minimum offer. Where they exist, buyers learn to wait, and **round-aware pricing data** (current round, previous reserves, expected next reserve, probability of sale) becomes the core paid feature.
- Very low sale rates in Asian bank auctions (Singapore about 5%, China about 23% clearance) suggest Indian bank auctions may also show high failure and repeat-listing rates. Linking repeated listings of the same asset (by address, borrower, bank and branch) is therefore the key data-engineering task.
- Where official statistics do not isolate auctions (Malaysia's NAPIC), private portals become the de facto statistics source and gain press visibility (AuctionGuru, LelongTips, Leilão Imóvel). This is a low-cost marketing channel an Indian entrant can copy.

### Gaps
- Pricing and features of Malaysian portals (lelongtips.com.my returned 403; AuctionGuru, ilelong) were not verified, including whether they display round number and prior reserves per listing.
- No aggregate Spanish "desierta" rate or Spanish analytics vendor was found.
- The Italian per-round reduction rule (commonly "up to one quarter") was not verified from a primary source, and no Italian deserted-auction rate was found.
- Brazilian aggregator business models and pricing (Leilão Imóvel, Zuk, Resale) were not researched in depth.
- Other markets (Korea's court auction data firms, Japan's BIT system, Thailand's LED) were not covered.

## 5. Lessons: which features proved valuable and monetisable abroad

### Takeaway
Abroad, money is made at three layers:
1. **Transaction fees.** A buyer's premium of about 5% with a $2,500 floor (Auction.com, Xome, Hubzu) or seller/government fees (Bid4Assets).
2. **Workflow SaaS for investors.** Alerts, saved searches, owner contacts and per-county auction tracking at $40–$600/month (Foreclosure.com, PropertyRadar, EIG).
3. **Enterprise data licensing.** API, bulk and cloud delivery from $500/month to custom contracts (ATTOM).

Free market reports (ATTOM monthly, Auction.com quarterly, EIG monthly, China Index Academy monthly and annual, Knight Frank quarterly) work as marketing and authority-builders rather than direct revenue. The features that repeatedly appear as differentiators are:
- auction history across rounds (EIG, China Index Academy);
- sale-rate and clearance statistics;
- discount by round (China's 一拍 vs 二拍; Malaysia's −10%);
- intraday postponement, cancellation and opening-bid-drop tracking (PropertyRadar);
- price-to-value ratios that need a valuation model (Auction.com's "% of estimated retail market value").

### Cited Findings
- **Auction history and re-offer tracking are sold as paid features.** EIG shows unsold lots' "available at" price and lots offered "for the second or third time" ([EIG/Property Tribes](https://www.eigpropertyauctions.co.uk/news/blog/property-tribes-eig-worked)), with results back to 1991 ([EIG blog](https://www.eigpropertyauctions.co.uk/news/blog/why-it-so-important-use-eig-search-whether-property-has-been-auction)).
- **Outcome tracking with intraday cadence is sold per county.** PropertyRadar's trustee-sale tracking updates every 15 minutes on sale day and reconciles past sales against the trustee's deed ([PropertyRadar Help](https://help.propertyradar.com/en/articles/4642188-are-trustee-sales-and-auctions-tracked-in-all-states)). It is priced as an add-on "starting at $40/County" ([PropertyRadar pricing](https://www.propertyradar.com/pricing), search snippet).
- **Alerts and monitoring are bundled into every tier.** PropertyRadar plans include "property alerts", "monitored properties" (10k–50k) and marketing automation. — [PropertyRadar pricing](https://www.propertyradar.com/pricing)
- **Sale-rate metrics plus price-to-value metrics** are the headline KPIs of Auction.com's quarterly Dispatch: sales rate, credit-bid-to-value, reserve-to-value and price paid as a % of "estimated retail market value". They require an AVM-type value estimate. — [HousingWire Q2 2026](https://www.housingwire.com/articles/q2-2026-foreclosure-auctions-fha/); [HousingWire Q3 2026](https://www.housingwire.com/articles/foreclosure-auctions-up-25-in-the-past-year-hit-a-post-pandemic-peak/)
- **Round-mix and discount-by-round analytics** are the core of Chinese judicial-auction reporting:
  - 二拍 at 46.9% of 2025 sales ([Beijing News](https://www.bjnews.com.cn/detail/1768916489169552.html)).
  - Shanghai 一拍 at 83.1% vs 二拍 at 71.3% of appraisal, 1.94 sessions per sale, 62 days to sale ([36Kr / 中指](https://www.36kr.com/p/3470173845739137)).
- **Lender-side analytics** are a distinct product. Auction.com's Seller Strategy Report pitches outcomes to lenders: $1.2bn surplus generated, and REO holding time cut 52% by online auctions. — [AAPL](https://aaplonline.com/articles/market-trends/foreclosure-sales-have-generated-1-2-billion-in-surplus-funds-for-distressed-homeowners-since-2016-according-to-auction-com-seller-strategy-report/)
- **The two-sided model** pairs data with seller tooling: EIG sells auctioneers catalogue, hosting, legal-pack and online-auction services alongside buyer subscriptions ([EIG](https://www.eigpropertyauctions.co.uk/about/company)). ATTOM lists portals, lenders, insurers, marketers, government and institutional investors as buyers ([ATTOM](https://www.attomdata.com/data/foreclosure-data/)).
- **Price points for reference (Dec 2026):**
  - Foreclosure.com about $39.80/month ([Gerald](https://joingerald.com/learn/saving--investing/foreclosure-com-review-guide)).
  - PropertyRadar $99–$599/month ([PropertyRadar](https://www.propertyradar.com/pricing)).
  - ATTOM API from $500/month ([ATTOM](https://www.attomdata.com/solutions/delivery/property-data-api/pricing/), search snippet).
  - EIG: anecdotal "about £200 for a few months" ([EIG/Property Tribes](https://www.eigpropertyauctions.co.uk/news/blog/property-tribes-eig-worked)).
  - Buyer premium: 5% or $2,500, whichever is greater ([Xome FAQ](https://www.xome.com/faq)).

### Inferences
- **Most transferable to India:**
  1. **Asset-level auction history across rounds and banks.** Link repeated SARFAESI e-auction notices for the same property and show each round's reserve, EMD, date, outcome and the % cut between rounds. This is EIG's and China Index Academy's core.
  2. **Sale-rate and clearance statistics by bank, city, asset type and round**, published monthly as a free "index" for PR and sold in depth to banks, ARCs and investors (Auction.com, EIG and China Index Academy models).
  3. **Discount-by-round and next-reserve prediction** (Chinese 二拍 behaviour; Malaysia's −10%).
  4. **Reserve-to-market-value ratio**, which needs an AVM or circle-rate proxy (Auction.com's ratio metrics).
  5. **Alerts and watchlists** with a per-geography upsell (PropertyRadar per-county add-on).
- The richest outcome data abroad comes from **being the platform** (Auction.com) or from **manual or near-real-time monitoring plus later reconciliation with deeds or registry records** (PropertyRadar). An Indian data-only entrant will probably need to infer outcomes: a re-listing implies the asset was unsold; disappearance or a sale-confirmation notice implies it was sold. This should be validated against registry or bank disclosures where possible.
- Lender-facing products (recovery benchmarking, time-to-sale, reserve-setting guidance) may monetise better than retail subscriptions. Retail tiers abroad are cheap ($40/month) and churn-prone, while lender and enterprise licences are priced by quote.

### Gaps
- Direct evidence of which features drive conversion or retention (e.g., churn by feature) is not public for any vendor.
- No revenue figures were found for EIG, PropertyRadar, Foreclosure.com, ATTOM or China Index Academy's auction products. Only Altisource (Hubzu's parent) discloses relevant segment revenue.
- No foreign vendor was found that publishes a statistically modelled "probability of sale per round" product. This may be a white space, or may simply not be publicly documented.
