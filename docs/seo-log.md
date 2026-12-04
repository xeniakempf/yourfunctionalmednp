# SEO & AI-visibility log

Weekly log kept by the scheduled SEO agent. Newest run first.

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
5. Redirect fix (safe, held here to avoid a second deploy this run): old Wix blog addresses /functional-medicine-blog/tags/*, /hashtags/*, /page/* now redirect to the blog. The existing /functional-medicine-blog/* catch-all never fires on Netlify; /functional-medicine-blog/tags/functional-medicine-austin is still in search results and was a live 404.

### Follow-up (same day): why the site doesn't show up for its own name
- The quick search index used in the weekly check is thin/stale. A deeper search for "Xenia Kempf" FNP Austin does return yourfunctionalmednp.com (home page and two old Wix addresses), so the site is indexed; it just ranks below directories.
- Name/address mismatch: Yelp and Yahoo Local list the practice as "Balanced by Xenia" at 3807 E 51st St, while the site says Your Functional Health at 6850 Austin Center Blvd. Mixed names and addresses weaken name searches; the listings need updating by Xenka.
- The new site went live on Netlify in mid-October 2026 (replacing Wix), so Google is still re-learning the addresses.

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
