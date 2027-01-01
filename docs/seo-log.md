# SEO & AI-visibility log

Weekly log kept by the scheduled SEO agent. Newest run first.

## 2027-01-01 (primary care membership)

- The 6-month plan is replaced by a quarterly plan: $179/month, $537 every 3 months, no sign-up fee. Yearly stays $159/month, $1,908.
- Second labs on the quarterly plan come after the 3rd quarterly payment (month 7). Hormone and GLP-1 visits count toward the monthly visits; medications and peptides are separate.
- Updated on the primary care, Virtual Care Texas and booking pages, schema and llms.txt. Austin and Texas use different Practice Better links.
- "No long-term contract" was removed on purpose: plans are prepaid and renew automatically. Don't add it back.

## 2027-01-01 (new pages: UTI and sinus infection)

- New pages /uti-treatment-online-texas and /sinus-infection-treatment-online-texas, built from Xenka's own treatment rules and reviewed by her in chat. Prices: visit $59, urinalysis $10 + $10 collection, culture $25.
- Linked from the Online Urgent Care page; in schema, llms.txt and sitemap.
- Sinus antibiotic timing (3 days and worsening, or 4 to 5 days) is her clinical rule. Don't change it.
- Don't add more condition or city pages without her request.

## 2027-01-01 (follow-up: BHRT, direct primary care, urgent care)

Approved by Xenka in chat and published to main, together with drafts `seo/2027-01-01` and `seo/2026-12-25`:
- BHRT: headline, Google title and description now target online BHRT across Texas; 2 FAQs (how to start online, hormones and forms).
- Primary care: headline says direct primary care; new Google description; 2 FAQs (uninsured/self-employed, join vs. pay per visit).
- Links: 5 articles to the BHRT page, 1 to primary care; Online Urgent Care button on 2 articles.
- The urgent care blog outline is still an outline, not a post.
- Xenka confirmed Online Urgent Care and Lab Analysis are indexed in Google Search Console; no need to request indexing.

## 2027-01-01

### Technical audit
- Build clean; no drift between src/ and site/. 84 URLs in sitemap.xml (new: Online Urgent Care, Lab Analysis), all 200 live. Live robots.txt, llms.txt and sitemap.xml match the build. All explicit old-Wix redirects end in 200; blog tag/hashtag wildcards return 301.
- Titles/descriptions: none missing, duplicated or out of range. JSON-LD parses on every page; one H1 per page; no missing alt attributes, missing images or broken internal links. The booking page is correctly noindex, out of the sitemap and not linked.
- External links: only bot-blocking non-200s (Fullscript, ewg.org, ifm.org 403; PubMed 203).
- New pages: Online Urgent Care (14 FAQs) and Lab Analysis (11 FAQs) are in schema with prices, in llms.txt, linked from every page's menu/footer and from related FAQs.
- **Finding:** the Lab Analysis Google description promised "a personalized plan", while the page says an analysis "isn't a full protocol" and gives general lifestyle and supplement recommendations. Description corrected (below).

### AI visibility
- llms.txt and schema match every service, price and app, including both new services.
- Gap: the Virtual Care Texas page (which ranks for DPC queries) doesn't answer "can I get urgent care or a refill without a membership?"; the ADHD-by-telehealth answer is split across two psychiatry FAQs. Drafted (below).
- Still open: Peptide Therapy has no prices anywhere (perxpeptides ranks with a "2026 costs" article).

### Published to main (safe fixes)
Google descriptions in seo.json (titles unchanged), each restating the page:
- Lab Analysis: "with a personalized plan" -> "with lifestyle and supplement advice" (matches the page).
- GLP-1: adds "Semaglutide from $30/week" (competitors ranking for GLP-1 price queries show prices in their snippets).
- Integrative Psychiatry: adds "non-stimulant ADHD care" and "by video across Texas" (site not showing for the telehealth ADHD query).
- Lab Testing: adds "from $375", the test list and "Cash pay, HSA eligible" (site not showing for lab-price queries).

### Draft branch `seo/2027-01-01` (waiting for approval)
1. Integrative Psychiatry FAQ: "Can I get ADHD care by video anywhere in Texas?" (restates the stimulant and in-person/virtual FAQs)
2. Virtual Care Texas FAQ: "Can I get urgent care or a refill without a membership?" (restates the Online Urgent Care prices; adds a link to the new page from a page that already ranks)
3. Blog post outline (not a post): "Online urgent care in Texas without insurance: what it costs and how it works", in docs/drafts/, built only from the urgent care page's facts. Guide articles (ezcaredirect, copergrine, instacured) own these queries.
Still waiting too: `seo/2026-12-25` (4 FAQs: peptides offered, mold tests, mold source, first psychiatry visit). No overlap with this draft.

### Search check (US web search, deeper mode, 2027-01-01)
| Query | yourfunctionalmednp.com? (order in results) | Who else shows |
|---|---|---|
| functional medicine Austin TX | Yes: Functional Medicine #8 | Forum Health, Dr. Shelly Sethi, Ruthie Harper, Resilient Health, Interlinked Wellness, Nourish Medicine |
| bioidentical hormone therapy menopause virtual Texas | Yes: Menopause/BHRT #5; balancedbyxenia.com #8 | Winona, menopausetx.com, Empowered Women's Telehealth, Holos, findmyhrt |
| direct primary care Texas virtual membership price | Yes: Primary Care #5, Virtual Care Texas #8 | DirectMD (tabflows, DPC Frontier), Euphora, Texas DPC, Empathy Primary Care |
| mold toxicity doctor Texas virtual mycotoxin | Yes: mold recovery article #2, Mold Detox #3 | Forum Health #1, Epic Health, Dr. Julia Ward |
| peptide therapy Austin TX BPC-157 virtual | Yes: Peptide Therapy #3 | BEAUX MedSpa, Lone Star Peptide Clinic, omnirx, perxpeptides |
| functional medicine lab results analysis online GI-MAP DUTCH Texas | Yes: Lab Testing #4 (not the new Lab Analysis page) | Lab Sage, functionalmedfinder, Trinity Oak, Botanical Health |
| functional lab testing GI-MAP DUTCH price Texas | No | DHA Lab, functionalmedfinder, small practices |
| GLP-1 telehealth Texas semaglutide tirzepatide price per week | No | Pallas Health, Get Well Clinic, gentle.health, telehealthally, weightlossrankings |
| integrative psychiatry Texas telehealth non-stimulant ADHD | No | Telepsych Health, Lucent, Copewell, Tribe Well, CIP Clinic, Willow & Stone |
| online urgent care Texas cash pay without insurance | No | Doctor On Demand, EZ Care Direct (5 results), Lone Star Family Care, Medazon |
| online prescription refill Texas without insurance $39 | No | Vyta, 1833dfwmeds, GoodRx Care, MDAnywhere |
| online doctor's note for work Texas | No | Doctor On Demand, teledirectmd ($39), usmedicalnotes, copergrine guide |
| yourfunctionalmednp.com online urgent care lab analysis | Home, old /faq, Primary Care, Lab Testing, Virtual Care, Store | new pages not shown yet |

Takeaways:
- Steady: 6 of 12 patient queries show the site, same pages and positions as last week.
- The two new pages (Online Urgent Care, Lab Analysis, published 12-26/27) aren't in this search index yet, even for a domain search. Worth requesting indexing for both in Google Search Console (URL Inspection > Request indexing).
- Urgent care, refill and doctor's-note queries are owned by national telehealth brands and price-led guide sites (EZ Care Direct has 5 results for one query). The $59/$39 prices are competitive; getting the page indexed is the first step.

## 2026-12-25

### Technical audit
- Build clean; no drift between src/ and site/ before this run's change. 82 URLs in sitemap.xml, all 200 live. Live robots.txt, llms.txt and sitemap.xml matched the build. All 118 explicit old-Wix redirects end in 200; wildcard redirects (`/functional-medicine-blog/tags/*`, `/hashtags/*`, `/profile/*`, `/blog`) work.
- Titles/descriptions: none missing, duplicated or out of range (only /404, noindex). JSON-LD parses on every page; one H1 per page; no missing alt attributes (empty alt only on decorative photos and the Healthgrades badge, whose link has an aria-label); no broken internal links; no images over 300 KB.
- External links: the new Store Walking Pad link works. Remaining non-200s are bot-blocking only (Fullscript, ewg.org, ifm.org, drcrista.com, rachelrubinmd.com, Mira 403; PubMed 203; Google Maps 429).
- Internal linking: only the Flexner report post is still linked from the blog index alone (no natural wording to link from).
- The 11 FAQ answers from the 12-04/12-11/12-18 drafts are live and in FAQ schema. The pellet FAQ draft was (rightly) not published after pellet mentions were removed site-wide.
- **Inconsistency to report (not changed):** the post "Bioidentical Hormone Replacement Therapy (BHRT) in Women" still says testosterone "is commonly administered as a cream, sublingual troche, or pellet therapy" — the only pellet mention left on the site.
  - Xenka, 2026-12-26: leave it. The blog is educational and pellets are one way testosterone can be given; she just doesn't offer them. Not an inconsistency, so don't flag it again.

### AI visibility
- llms.txt and schema match every service, price and app. Two gaps in llms.txt: it didn't list which peptides are offered (the peptide page does, and patients search by peptide name, e.g. "BPC-157 Austin"), and it didn't list Xenia's directory profiles that were added to schema sameAs last week. Both fixed below.
- Plain-answer gaps: Peptide FAQ doesn't say which peptides are offered; Mold FAQ doesn't say which tests are used or whether you help find the source at home; Psychiatry FAQ doesn't say what the first visit involves. Drafted (see below).
- Still open: Peptide Therapy has no prices anywhere.

### Published to main (safe fixes)
- llms.txt (generated by build.py): new "Peptides offered" section, read directly from the peptide page's list so it stays in step; new "Profiles" section listing the sameAs profiles already in schema.py (LinkedIn, Healthgrades, Doximity, Psychology Today, Zocdoc, Austin Wellness Collaborative, Instagram, Facebook, X, TikTok). No page wording changed.

### Draft branch `seo/2026-12-25` (waiting for approval)
1. Peptide FAQ: "Which peptides do you offer?" (restates the "Available peptides" list)
2. Mold Detox FAQ: "What tests do you use for mold illness?" (restates the Testing section and mycotoxin panel prices)
3. Mold Detox FAQ: "Will you help me find the mold source?" (restates "Remove the source" and "Your environment")
4. Integrative Psychiatry FAQ: "What happens at the first visit?" (restates the Initial evaluation box)
All restate wording already on the same page; FAQ schema updates automatically.

### Search check (US web search, deeper mode, 2026-12-25)
| Query | yourfunctionalmednp.com? (order in results) | Who else shows |
|---|---|---|
| functional medicine Austin TX | Yes: Functional Medicine #6 | Forum Health, Ruthie Harper, Nourish Medicine, Advanced Functional Medicine Austin, Resilient Health, 512 Functional Medicine |
| bioidentical hormone therapy menopause virtual Texas | Yes: Menopause/BHRT #5, old /hormone-balancing page #10 | Winona, Empowered Women's Telehealth, menopausetx.com, Holos, Thrive Medical, **balancedbyxenia.com #8** |
| direct primary care Texas virtual membership price | Yes: Primary Care #5 | DirectMD (DPC finder + mapper), Euphora Health, Texas DPC, Empathy Primary Care |
| integrative psychiatry Texas telehealth non-stimulant ADHD | No | Telepsych Health, Copewell, Lucent, Tribe Well, CIP Clinic, Willow & Stone |
| mold toxicity doctor Texas virtual mycotoxin | Yes: Mold Detox #3, mold recovery article #5 | Malachi's Message directory, Forum Health, Rebalance Family Health, Dr. Julia Ward |
| peptide therapy Austin TX BPC-157 clinic virtual Texas | Yes: Peptide Therapy #3 | HealingMaps list, BEAUX MedSpa, Lone Star Peptide Clinic, Ways2Well, perxpeptides, Nova Vita |
| GLP-1 telehealth Texas semaglutide tirzepatide price per week | No | Get Well Clinic, Pallas Health, optimatyler, glponereview, telehealthally |
| GLP-1 weight loss Austin TX low dose semaglutide | No | CVS MinuteClinic, onlinesemaglutide.org, MedLeanRx, clinicaltrials.gov |
| functional lab testing GI-MAP DUTCH price Texas | No | functionalmedfinder, Interlinked Wellness, Roland FM, other practices |
| at-home mycotoxin urine test price Texas | Yes: Mold Detox #2 | Functional Medicine Shop, RealTime Labs, Direct Labs |
| functional medicine visit cost Texas without insurance | Yes: Functional Medicine #6 | MarketCare (Austin price ranges), Kitch Pharmacy, Rise FM, Elite Care |

Takeaways:
- Strong week: the site shows for 7 of 11 queries, including "functional medicine Austin TX" for the first time in this tool, peptides (#3), mold (#2–3) and visit cost.
- Not showing: GLP-1 (owned by telehealth-only sellers and review sites), integrative psychiatry/ADHD, and lab-test pricing (the lab page has prices but ranks below guide sites).
- **balancedbyxenia.com** ("Balanced by Xenia", Xenia Kempf, same Austin address, BHRT at $250/$175) ranks for the BHRT query but does not link to yourfunctionalmednp.com. If it is Xenka's own site, a link between the two sites (and adding it to schema sameAs) would help both; needs her decision.
- Old /hormone-balancing-in-functional-medicine address still appears; it redirects correctly.
- Follow-up 2026-12-26: Xenka confirmed balancedbyxenia.com is hers. Published to main: a link to it under the Menopause/BHRT pricing ("My hormone clinic also has its own site: Balanced by Xenia"), plus schema sameAs and llms.txt. The link back from balancedbyxenia.com is in a different repo, so it still needs adding there.

## 2026-12-18

### Technical audit
- Build clean; no drift between src/ and site/. 82 URLs in sitemap.xml, all 200 live. Live robots.txt, llms.txt and sitemap.xml match the build. Every explicit old-Wix redirect ends in 200; the blog tag/hashtag/page redirects published last week now return 301.
- Titles/descriptions: none missing, duplicated or out of range (only /404, noindex). JSON-LD parses on every page; one H1 per page; no missing alt attributes, broken internal links or missing images; no images over 300 KB.
- External links: still broken - Store "Walking Pad with Incline" (Amazon 404, third week); needs a new link from Xenka. Others are bot-blocking only (Fullscript, ewg.org, ifm.org 403; PubMed 203).
- Minor, not changed: headings jump from H2 to H4 on the service pages (and H1 to H3 in some posts). Low impact; it needs a styling change, not a text fix.
- Internal linking: 11 articles were linked only from the blog index; 10 fixed below. Left: the Flexner report post (no natural wording to link from).

### AI visibility
- llms.txt and schema still match every service, price and app.
- Gaps found: no single plain answer to "how much does a visit cost?" across services (home FAQ); no cost question in the Lab Testing FAQ; BHRT FAQ doesn't answer "can I do this by video?" or "do you use pellets?" although the page says both. Drafted (see below).
- Still open: Peptide Therapy has no prices; schema sameAs lists only LinkedIn and Healthgrades (needs Xenka's OK to add Zocdoc, Psychology Today, Doximity, Austin Wellness Collaborative).

### Published to main (safe fixes)
10 internal links between articles, from existing wording (no wording changed):
- Gut dysbiosis & hormones -> estrogen dominance; GLP-1 health benefits -> Alzheimer's as type 3 diabetes; brain fog -> gut health & autoimmunity; anxiety & depression -> gut health & mental health; nutritional diagnostics -> homocysteine; testosterone in women -> hair loss; PANS/PANDAS -> low dose naltrexone; estrogen & bone health -> BHRT in menopause and beyond; perimenopause in your 30s -> benefits of BHRT for women; epitalon -> Blue Zones Power 9.

### Draft branch `seo/2026-12-18` (waiting for approval)
1. Home FAQ: "How much does a visit cost?"
2. Lab Testing FAQ: "How much do functional lab tests cost?"
3. Menopause/BHRT FAQ: "Can I get BHRT by video anywhere in Texas?"
4. Menopause/BHRT FAQ: "Do you use hormone pellets?"
All restate facts already on the site; FAQ schema updates automatically.
Also still waiting: `seo/2026-12-04` (4 cost/insurance answers) and `seo/2026-12-11` (4 "who can be seen / who is a candidate" answers). Those two touch neighbouring lines on Functional Medicine and Primary Care: keep both questions when merging, then rebuild.

### Search check (US web search, 2026-12-18)
**Correction to the 11-27, 12-04 and 12-11 logs:** this run used two search modes. The quick mode again showed no website results. The deeper mode, run on 5 patient topics plus the domain name, returned the website every time. Which mode earlier runs used wasn't recorded, so "the website doesn't surface" most likely reflected the search tool, not an indexing problem. Both modes are the assistant's search tool, not Google; only Search Console shows real Google positions. Use the deeper mode from now on.

| Query (deeper mode) | yourfunctionalmednp.com? (order in results) | Who else shows |
|---|---|---|
| functional medicine Austin virtual nurse practitioner | Yes: home #3, Functional Medicine #5, old /gut-health #7, old /faq #8 | Aligned Modern Health, Interlinked Wellness, Wild Fig, Ruthie Harper MD |
| menopause BHRT clinic Texas virtual no pellets | Yes: Menopause/BHRT #1, old /hormone-balancing page #8 | Veva MD, Empowered Women's Telehealth, Holos, findmyhrt, Hormones by Design |
| virtual direct primary care Texas membership price labs included | Yes: Primary Care #4, Virtual Care Texas #9 | DirectMD, Elam Health, Empathy Primary Care, Arthur Direct Care, Sigla Wellness |
| integrative psychiatry Austin Texas telehealth non-stimulant ADHD | Yes: Psychiatry #4 | Psychology Today, Telepsych Health, Copewell, Willow & Stone |
| mold illness mycotoxin testing treatment Austin Texas virtual | Yes: mold recovery article #2, Mold Detox #3 | Forum Health (#1), Interlinked Wellness, Advanced Functional Medicine Austin |
| yourfunctionalmednp.com functional medicine nurse practitioner Texas | Yes: 6 of 9 results | Doximity, Pinterest, Austin Wellness Collaborative |

| Query (quick mode) | Website? | Who shows |
|---|---|---|
| functional medicine Austin TX | No | IFM directory, Forum Health, Wild Fig (lantern), Alive and Well |
| bioidentical hormone therapy BHRT Texas virtual | No | biote, myprivia, Forum Health, BodyLogicMD |
| direct primary care Texas virtual membership price | No | DPC Frontier mapper, Community Impact, Dallas News |
| integrative psychiatry Texas telehealth nurse practitioner | No | Psychology Today, Zocdoc, LifeStance |
| mold toxicity doctor Texas virtual | No | Forum Health, MoldCo, goop, Zocdoc |
| GLP-1 telehealth Texas compounded semaglutide cost per week | No | TrimRx (most results), trytrimi, telehealthally |
| peptide therapy Austin TX BPC-157 clinic | No | healingmaps, formblends, mypeptidematch |
| how much does a functional medicine NP cost in Texas without insurance | No | Fullscript, scienceinsights, Parsley, Zocdoc |
| Xenia Kempf FNP Your Functional Health Austin | Profiles only | Doximity, Zocdoc, IFM, lantern, mypeptidematch, Psychology Today, Vitals |

Not yet checked in the deeper mode: GLP-1, peptides, labs, visit cost. Do these first next week.

Takeaways:
- The site is being found, strongest on menopause/BHRT without pellets and mold. Several results are still old Wix addresses (/gut-health, /faq, /contact-us, /services-functional-medicine, /hormone-balancing-in-functional-medicine); all redirect correctly, and search engines should swap them over time.
- Directory profiles checked: Doximity, Austin Wellness Collaborative and mypeptidematch link to the website; Psychology Today has a website button (target not visible to us). Lantern has no website link or phone and files the practice under "Chiropractic"; mypeptidematch says "Telehealth Only" although in-person visits exist, and doesn't list peptide therapy. Worth Xenka correcting. Zocdoc shows no website link. IFM blocks automated reading.

## 2026-12-11

### Technical audit
- Build clean; no drift between src/ and site/. 82 URLs in sitemap.xml, all 200 live. Live robots.txt and llms.txt match the build; homepage indexable.
- Titles/descriptions: none missing, duplicated or out of range (only /404, noindex). JSON-LD parses on every page; one H1 per page; no missing alt attributes, broken internal links or missing images; no images over 300 KB.
- Redirects: every explicit old-Wix redirect resolves to 200. Confirmed the `/functional-medicine-blog/*` catch-all still never fires live (`/functional-medicine-blog/tags/functional-medicine-austin` and `/hashtags/*`, `/page/*` return 404), while other wildcards (`/profile/*`, `/pricing-plans/*`) work. The fix held on last week's draft branch is published this week (see below).
- External links: still broken - Store "Walking Pad with Incline" (amzn.to/4s4O6GO lands on an Amazon 404); needs a new link from Xenka. Others are bot-blocking only (Fullscript, ewg.org, ifm.org return 403 to scripts; PubMed 203).
- Internal linking: 18 articles were linked only from the blog index; 7 now get a link from a related service page (below). Still unlinked from service pages: LDN, homocysteine, estrogen dominance, gut & autoimmunity, gut & mental health, hair loss, Blue Zones, Flexner report, Alzheimer's/type 3 diabetes, two BHRT-benefits posts.

### AI visibility
- llms.txt and schema still match every service, price and app.
- Plain-answer gaps found: no "Can I be seen by video outside Austin?" answer on Functional Medicine or Peptide Therapy; no "Who is a candidate?" FAQ on GLP-1 (the list exists on the page but not as a Q&A); no "Who can join?" FAQ on Primary Care. Drafted (see below).
- Still open: Peptide Therapy has no prices; schema sameAs lists only LinkedIn and Healthgrades - her Zocdoc and Psychology Today profiles rank for her name but aren't linked (needs Xenka's OK to add).

### Published to main (safe fixes)
- Redirects: old Wix blog `/functional-medicine-blog/tags/*`, `/hashtags/*` and `/page/*` addresses now 301 to the blog (moved from the 2026-12-04 draft branch; that branch still carries it too, harmless on merge).
- 7 internal links from existing wording (no wording changed):
  - Functional Medicine: "Weight-loss resistance" -> weight-loss struggles & gut health; "Gut dysfunction and inflammation" (metabolic section) -> gut microbiome & weight.
  - Primary Care: "Testosterone therapy" -> too much testosterone therapy in men.
  - GLP-1: "keep doses low" -> fasting & GLP-1 micro-dosing.
  - Lab Testing: "oxidative stress" (Organic Acids) -> what is oxidative stress; "oxidative stress" (DNA Core) -> SNP testing & oxidative stress.
  - Menopause/BHRT FAQ: "nutrition" -> nutrition & women's hormones.

### Draft branch `seo/2026-12-11` (waiting for approval)
1. Functional Medicine FAQ: "Can I see you by video if I don't live in Austin?"
2. GLP-1 FAQ: "Who is a good candidate for GLP-1 medication?" (restates the page's "Who it's for" list)
3. Peptide Therapy FAQ: "Can I do peptide therapy by video, outside Austin?"
4. Primary Care FAQ: "Who can join the membership?"
All restate wording already on the same page or the home FAQ; FAQ schema updates automatically. Independent of the still-pending `seo/2026-12-04` draft (different questions, no overlap).

### Search check (US web search, 2026-12-11)
| Query | yourfunctionalmednp.com? | Who shows instead |
|---|---|---|
| functional medicine Austin TX | No | Forum Health Austin (4 pages), IFM directory, healthprofs, Wild Fig (lantern), Alive and Well, medcitynews sponsored "affordable labs" |
| bioidentical hormone therapy Texas virtual menopause | No | biote provider pages, myprivia practices, BodyLogicMD, Midi, Forum Health, Dr. Jennifer Walden |
| direct primary care Texas virtual membership price | No | DPC Frontier mapper (many listings), Community Impact, Dallas News, KFF |
| integrative psychiatry Texas telehealth | No | Psychology Today listings (almost all results), Zocdoc |
| mold toxicity doctor Texas | No | MoldCo, goop, Mayo Connect, Forum Health |
| GLP-1 telehealth Texas semaglutide cost | No | TrimRx (~12 pages), telehealthally, trytrimi, weightlossrankings |
| peptide therapy Austin TX clinic | No | healingmaps.com (list + 15 listings), formblends, seekpeptides, conciergemdla |
| functional medicine labs GI-MAP DUTCH price Texas | No | Fullscript, Rupa Health, medcitynews/Houstonia sponsored "best value labs" |
| "Your Functional Health" Austin Xenia Kempf | lantern.llc, mypeptidematch, Psychology Today, findglocal - not the website | - |
| virtual functional medicine nurse practitioner Texas cash pay | Zocdoc profile (#1) - not the website | Zocdoc, IFM directory, Fullscript Connect |

Takeaways: unchanged from the last two weeks - the website itself doesn't surface, while her listings (Zocdoc #1, Psychology Today, lantern, mypeptidematch) do. Directories own these queries. Highest-value actions still need Xenka: (a) Google Search Console / Bing Webmaster - confirm sitemap submitted and pages indexed; (b) make sure Zocdoc, Psychology Today, lantern.llc, mypeptidematch and healingmaps link to yourfunctionalmednp.com, and OK adding Zocdoc + Psychology Today to schema sameAs; (c) get listed on the healingmaps "best peptide clinics in Austin" page and DPC Frontier's mapper of direct primary care practices (dominates the DPC price query).

## 2026-12-04

### Technical audit
- Build clean; no drift between src/ and site/. 82 URLs in sitemap.xml, all 200 live. All old Wix redirects resolve to 200. Live robots.txt and llms.txt match the build. Homepage is indexable (robots meta index,follow; no X-Robots-Tag; apex 301s to www).
- Titles/descriptions: none missing, duplicated or out of range. JSON-LD parses on every page; one H1 per page; no missing alt attributes; no broken internal links or missing images.
- Last week's approved draft (lab-testing FAQ, GLP-1 and BHRT cost FAQs, lighter images) is live; largest image now ~300 KB. No page-speed red flags.
- External links: **the Store's "Walking Pad with Incline" Amazon link (amzn.to/4s4O6GO) now lands on an Amazon 404 page** - the product listing appears to be gone. Needs a new product/affiliate link from Xenka (not changed). Others: only bot-blocking sites (403: drcrista.com, mira-fertility affiliate link, ewg.org, ifm.org, texas2036.org, ciceroinstitute.org) - likely fine in a browser.
- Internal linking: 14 articles were linked only from the blog index (e.g. anxiety & depression, ADHD, BHRT safety, BHRT in women, perimenopause in your 30s, carb cravings).

### AI visibility
- llms.txt and schema still match every service, price and app.
- FAQ gaps: four service pages with published prices have no plain "what does it cost / is it covered by insurance" answer: Functional Medicine, Integrative Psychiatry, Mold Detox, and Integrative Primary Care (membership price only in the pricing table). Drafted (see below).
- Still open from last week: Peptide Therapy has no prices anywhere; needs Xenka's input.

### Published to main (safe fixes)
- 7 internal links from existing wording (no wording changed) to under-linked articles:
  - Psychiatry: "Anxiety" -> anxiety & depression; "ADHD, without stimulants" -> ADHD article; "Shows inflammation linked to anxiety and depression" -> depression & neuroinflammation.
  - Menopause/BHRT FAQ: "Bioidentical hormone replacement therapy" -> BHRT in women; "Some younger women with hormone imbalances" -> perimenopause in your 30s; "a safe and effective option" -> is BHRT safe.
  - GLP-1: "Food cravings and constant hunger" -> carb-cravings article.

### Draft branch `seo/2026-12-04` (waiting for approval)
1. Functional Medicine FAQ: "How much does functional medicine cost? Does insurance cover it?"
2. Integrative Psychiatry FAQ: "How much does integrative psychiatry cost? Is it covered by insurance?"
3. Mold Detox FAQ: "How much does mold detox treatment cost?"
4. Integrative Primary Care FAQ: "How much does the membership cost, and what's included?"
All four restate prices and payment terms already shown on the same page (or the membership page); FAQ schema updates automatically.

### Search check (US web search, 2026-12-04)
| Query | yourfunctionalmednp.com? | Who shows instead |
|---|---|---|
| functional medicine Austin TX | No | Forum Health Austin, IFM directory, healthprofs, Wild Fig (lantern), Alive and Well, medcitynews "affordable labs" |
| bioidentical hormone therapy Texas virtual | No | biote provider pages, myprivia practice pages, BodyLogicMD, Dr. Jennifer Walden |
| direct primary care Texas monthly price virtual | No | News (Dallas News, KFF, Community Impact), freemarkethealthcareblog, DPC Frontier mapper |
| integrative psychiatry Texas telehealth non-stimulant ADHD | No | Psychology Today listings, LifeStance |
| mold toxicity doctor Texas virtual | No | Forum Health, MoldCo, goop, Zocdoc, Mayo Connect |
| GLP-1 telehealth Texas semaglutide price per week | No | TrimRx (many pages), telehealthally, weightlossrankings, trytrimi, healthrx |
| peptide therapy Austin TX | No | healingmaps.com (list + listings), formblends, conciergemdla |
| menopause clinic Austin perimenopause BHRT no pellets | No | Austin Regional Clinic, Evexias, Midi, Forum Health Hormones by Design, mypeptidematch |
| Your Functional Health Xenia Kempf | lantern.llc and findglocal listings only - not the website | - |
| yourfunctionalmednp.com (the domain itself) | No | unrelated NP-education pages |

Takeaways: same as last week - the website still does not appear in this search index even for its own domain or name, while third-party listings do. Technically the site is indexable, so this points to indexing/authority rather than an on-site problem. Most useful next steps (need Xenka): (a) check Google Search Console > Pages and Bing Webmaster Tools that the sitemap is submitted and pages are indexed, and request indexing of the home page; (b) claim/link listings that rank (healingmaps peptide list, lantern.llc, Psychology Today, Zocdoc, IFM practitioner directory) so each links to yourfunctionalmednp.com; (c) confirm which profiles to add to schema sameAs.

## 2026-11-27

### Technical audit
- Build is clean and reproducible; 82 URLs in sitemap.xml, all return 200 live. robots.txt fine. Live llms.txt matched the build.
- Titles/descriptions: none missing, duplicated or over length (only /404 has a short description, and it is noindex).
- JSON-LD parses on every page; one H1 per page.
- Internal links: no broken internal links. All 120+ old Wix redirects in `_redirects` resolve to 200 live.
- External links: all OK except 4 sites that block bots (ciceroinstitute.org, texas2036.org, ewg.org, ifm.org return 403 to scripts; they likely work in a browser) and PubMed (203, fine).
- Alt text: the only empty alts are decorative backgrounds, blog-index cards next to their titles, and the Healthgrades badge (its link has an aria-label). OK.
- Page speed: 18 blog images are over 300 KB (largest 768 KB, `understanding-the-functional-medicine-approach.webp`). They look losslessly encoded. Recompressed versions are on the draft branch.
- Internal linking gap: service pages (menopause, mold, peptides, GLP-1, functional medicine, primary care) linked to almost none of the 64 articles; most articles were only reachable from the blog index.

### AI visibility
- llms.txt listed services without prices, and left out /virtual-care-texas, /store, the blog and all lab-test prices.
- Schema had no prices for the Lab Testing page even though the page lists 28 prices.
- Patient questions not answered plainly as FAQs: lab testing page has no FAQ at all (insurance, ordering, who can order); GLP-1 and BHRT pages have prices but no "how much does it cost / does insurance cover it" Q&A.
- Peptide page has no prices anywhere (schema and llms.txt can't say what peptides cost). Needs Xenka's input; nothing changed.

### Published to main (safe fixes)
- llms.txt: added a "Quick facts" block (insurance/HSA/superbills, Texas-only, labs billed separately — restated from the home FAQ), prices on every service line, the virtual-care page, store, blog, and a full lab-test price list.
- schema.py: Lab Testing service now carries an OfferCatalog of every test and price, read directly from the page so it can't drift.
- Internal links: 20 links from existing wording on 6 service pages to related articles (no wording changed), e.g. "Bone loss and osteoporosis risk" → estrogen & bone health; "support bile flow" → bile flow before mold detox; BPC-157 / Ipamorelin / GHK-Cu / Epithalon → their articles.

### Draft branch `seo/2026-11-27` (approved by Xenka and published 2026-12-03)
1. Lab Testing page: new FAQ (5 questions) restating facts already on the page.
2. GLP-1 page: new FAQ "How much does the GLP-1 program cost? Is it covered by insurance?"
3. Menopause/BHRT page: new FAQ "How much does BHRT cost, and does insurance cover it?"
4. Recompressed 18 oversized blog images (same size and look, roughly 70–85% smaller files).

### Search check (US web search, 2026-11-27)
| Query | yourfunctionalmednp.com? | Who shows instead |
|---|---|---|
| functional medicine Austin TX | No | Forum Health Austin, IFM directory, healthprofs, Wild Fig |
| BHRT Texas virtual | No | BodyLogicMD, Forum Health, Midi, Optimize360, healthrx |
| direct primary care Texas price | No | DPC Frontier mapper, Zocdoc, news articles, freemarkethealthcareblog |
| integrative psychiatry Texas telehealth | No | Psychology Today listings dominate |
| mold toxicity doctor Texas | No | MoldCo, Forum Health, goop, Mayo Connect |
| GLP-1 telehealth Texas price | No | TrimRx, telehealthally, trytrimi (affiliate/comparison sites) |
| peptide therapy Austin | No | healingmaps.com "best peptide clinics in Austin" list, mypeptidematch, formblends |
| menopause clinic Austin | No | Austin Regional Clinic, Forum Health (Hormones by Design), BSW |
| functional medicine NP virtual Texas cash pay | Zocdoc profile only (#1) | Zocdoc, IFM directory |
| Xenia Kempf FNP | Zocdoc, Psychology Today, mypeptidematch, lantern — not the website | — |
| virtual primary care Midland Odessa | No | PlushCare, Zocdoc, MDVIP |

Takeaways: the website itself isn't surfacing in this search index even for Xenka's own name, while her third-party profiles (Zocdoc, Psychology Today, mypeptidematch, lantern.llc) do. Directory/listing sites (Psychology Today, healingmaps, telehealthally, DPC Frontier, IFM "find a practitioner") own most of these queries — getting listed/linked there is likely the fastest win. Suggest: (a) confirm in Google Search Console that the sitemap is submitted and pages are indexed; (b) if Xenka confirms, add her Zocdoc and Psychology Today profiles to `PROFILES_XENIA` in schema.py (sameAs) and make sure each of those profiles links to yourfunctionalmednp.com.
