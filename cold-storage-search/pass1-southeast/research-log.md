# Pass 1 — Southeast food production corridor
## Georgia first-pass research log

**Run date:** 2026-08-18
**Scope of this run:** `FIRST_PASS_STATE = GA` only. AL, TN, AR and NC not started.
**Workbook:** `cold-storage-targets-2026-08-18.xlsx` (6 tabs)

---

## Headline result

Georgia's population of independent, owner-operated public refrigerated warehouses that
fit the screen is **genuinely small — five companies**. That is not a shortfall in the
search; it is the finding. Three separate directories (the GCCA published member
directory, the Refrigerated & Frozen Foods Warehouse Guide, and the Georgia Department
of Agriculture licence register) were worked independently and converged on the same
short list. The state's cold storage capacity is overwhelmingly held by Americold,
Lineage, US Cold Storage and a wave of recent PE-backed greenfield builds.

| | Count |
|---|---|
| Distinct Georgia companies screened as candidate cold-chain operators | ~40 |
| Qualified targets on the `Targets` tab | **5** |
| Exclusion rows logged on `Excluded` | **38** |
| Sources logged on `Source_Log` | **28** |
| Manual follow-ups raised | **14** |

---

## What worked

**Georgia Department of Agriculture licence search — the single most valuable source.**
`https://www.forms.agr.georgia.gov/LicenseSearch`, programme 104 ("Food Safety — Food
Establishment Licences"). This is a public search tool with its own JSON endpoint. Thirty-one
keyword queries de-duplicated to 236 licensed Georgia food establishments. Every record
returns **company, contact person, street address, city, county, telephone, licence number,
issue date and expiry date** — which means it delivers both universe *and* a
government-sourced phone number in one pass. Every CONFIRMED main phone on the `Targets`
tab is cross-checked against this register. **Recommendation: this should be the first
source worked in every remaining state.** Queried at the rate the site serves, 2 s between
requests.

**GCCA's published 2021 Refrigerated Warehouse & Logistics Showcase and Member Directory.**
A freely published 32-page PDF containing the full IARW warehouse member list by state. The
member directory on gcca.org itself requires a login and was **not** accessed. The PDF is
laid out in four columns, so naive text extraction interleaves the columns into nonsense —
column-aware extraction by x-coordinate (columns start at x≈35, 170, 305, 445 on a 612 pt
page) recovers it cleanly. This produced the complete Georgia IARW member list.

**Refrigerated & Frozen Foods Warehouse Guide.** `robots.txt` permits `/directories/` with
`Crawl-delay: 10`, which was honoured. The site's own state filter does not actually filter,
so an A–Z index walk was used instead: 747 listing slugs, 32 of them Georgia. Its real value
was **cross-validation** — it surfaced no independent Georgia operator that GCCA and the
state licence register had not already found.

**Company websites.** Two Georgia operators publish unusually well. Eskimo Cold Storage
publishes a complete staff directory with titles, direct extensions and email addresses, plus
detailed facility specifications. Claxton Cold Storage publishes both facility
specifications and a named staff contact page. Between them these two account for most of
the CONFIRMED contact data in the workbook.

**Trade and local press.** The *Statesboro Herald* established that Claxton Cold Storage is
owned by Crider Foods and named the principal — an ownership fact available from no
database consulted. Local business journalism repeatedly outperformed commercial data
aggregators on ownership questions.

**OpenStreetMap Nominatim** geocoded four of six facility addresses.

---

## What was blocked or unavailable

### EPA RMP — the brief's designated best source produced nothing

This is the most consequential gap in the run, and it is worth stating plainly: **no RMP
data could be obtained for any facility.** Four independent routes were tested:

| Route | Result |
|---|---|
| EPA RMP Public Data Tool | **Offline.** EPA states it is "currently offline… evaluating enhancements to reflect changes to the Risk Management Program." |
| EPA ECHO REST services | **No RMP service exists.** All 14 ECHO services enumerated; `rmp_rest_services.get_facilities` returns HTTP 404. |
| EPA Envirofacts REST API | **`rmp_facility`: "The table is not available."** (`tri_facility` works on the same API, so this is a data-availability finding, not a connectivity problem.) |
| EPA Facility Registry Service | **Empty.** `frs_program_facility` filtered to `pgm_sys_acrnm=RMP` and `frs_naics` filtered to NAICS 493120 + RMP both return zero rows. |

Consequence: `ammonia_charge_lbs`, `rmp_program_level`, `rmp_last_filed` and
`rmp_5yr_accidents` are `NOT FOUND` for all five targets. Where a company publishes that it
runs ammonia (Claxton, Eskimo), `psm_applicable` is marked **Y / INFERRED** — reasoned from
system scale, not from a filing, and labelled as such.

**This is the highest-value manual action available.** File a FOIA at
`https://securefoia.epa.gov/` for RMP data excluding off-site consequence analysis, for NAICS
493120 facilities in the target states — file once, covering all five states, and file now,
because turnaround is measured in weeks. Doing so restores the single strongest technical
detail available for a cold outreach letter.

### Georgia Secretary of State — blocked

`https://ecorp.sos.ga.gov/BusinessSearch` sits behind a Cloudflare interstitial returning
HTTP 403 to every automated request, including `robots.txt`. Not bypassed. Consequence:
`entity_status`, `year_founded`, `officers_from_sos_filing` and registered agent are
`NOT FOUND` for all five targets. **This is a ten-minute manual job in an ordinary browser
for five companies** and should be done before any outreach — two of the five targets
currently have ownership resting on a licence *contact field* rather than a filing.

### Other blocks

- **USDA FSIS** — the MPI establishment directory CSV and the individual establishment
  pages both return HTTP 403 from the Akamai edge to automated requests. A Claxton Cold
  Storage FSIS page is visible in search indexes but could not be opened. Downloads fine in
  a normal browser.
- **Bizapedia** — $199/yr paywall. The only ownership name found for the highest-scoring
  target (Thomasville) comes from a *search-engine summary* of a Bizapedia page, not the
  page itself. Recorded as INFERRED and flagged for verification.
- **OpenCorporates** — HTTP 403.
- **GCCA live member directory** — member login required; not used. Current membership is
  therefore unverified; the member data here is from the 2021 published directory.
- **SQF / BRCGS certification directories** — not reached in this pass. Deferred, not
  blocked. No SQF or BRCGS status is claimed for any company on the `Targets` tab.

---

## Georgia-specific data-quality notes

- **Georgia's public data is unusually good on the licensing side and unusually bad on the
  corporate side.** The Department of Agriculture hands over contact names and phone numbers
  freely; the Secretary of State hands over nothing without a browser. The two are almost
  exact opposites of what most states offer.
- **The state licence "Contact" field is not an ownership record.** It is whoever signed the
  licence application. For Thomasville, Dry & Cold and Hiemal it is the only individual name
  in the public record, and it is recorded as LIKELY, never CONFIRMED, for that reason.
- **Claxton Cold Storage's published contact page is stale** — at least three rows pair one
  person's name with a different person's email address. Useful as a tech-maturity signal;
  dangerous if a name is used on a call without checking.
- **Three similarly named Forest Park cold storage web presences** (coldstorageatlanta.com,
  atlantacoldstorage.org, atlantabestcoldstorage.com) could not all be tied to licensed
  entities. `atlantacoldstorage.org` publishes detailed specifications but names no company,
  no address and no people — characteristic of a lead-generation page. It was deliberately
  **not** built into a target row.

---

## Where the client should spend manual effort

Ranked. Full detail on the `Manual_Followups` tab.

1. **File the EPA FOIA today, covering all five target states at once.** Long lead time,
   restores the best technical detail in the brief.
2. **Run five Georgia Secretary of State searches manually.** Ten minutes; closes the
   largest structured gap in the workbook.
3. **Make one call to Thomasville Cold Storage, (229) 226-3015.** It is the
   highest-scoring target (64), and a single call resolves the owner's identity, the
   75,000 vs 102,610 sq ft conflict, the refrigerant, and whether the Binswanger sale
   listing is dead or dormant.
4. **Make one call to (770) 415-5200.** Settles whether Dry & Cold Storage, Inc. is
   actually the operator behind coldstorageatlanta.com, which address is real, and whether
   the building clears the 20,000 sq ft floor.
5. **Check SQF/BRCGS/AIB directories for all five.** Cheap, and certification dates are
   exactly the kind of specific fact that makes an outreach letter land.

---

## Judgement calls made, and why

- **Georgia Cold Storage Co. was excluded on facility count (4 Georgia warehouses vs a cap
  of 3), not on quality.** It is family-owned by the Crisp family since the 1960s with
  John L. Crisp as President/CEO — otherwise the best-fitting company in the state. If the
  facility cap is treated as guidance rather than a hard rule, this is the first company to
  re-open. Its sister company, **Gulf States Cold Storage Co. (Andalusia and Dothan, AL)**,
  should be carried forward into the Alabama pass.
- **Atlanta Bonded Warehouse Corporation** was excluded the same way — nine licensed Georgia
  sites — despite being family-run.
- **Claxton Cold Storage was kept, not excluded as captive.** It is owned by Crider Foods,
  but it operates as a genuine public refrigerated warehouse: IARW/GCCA member, third-party
  export services, dedicated scheduling staff. The captive exclusion is for warehouses
  serving *only* their parent's product.
- **Hiemal Cold Storage was included at a score of 28 rather than dropped.** It is a real,
  independent, single-site Georgia cold storage operator that the screen surfaced. It is on
  the sheet because it qualifies, with the evidence thin enough that the row says so
  explicitly — not because it is worth pursuing yet.
- **Karen Reece's mobile number is recorded** because Eskimo Cold Storage publishes it
  itself, in its own staff directory, as a business contact. The rule against personal
  numbers targets numbers that surface incidentally; this one was published by the employer
  in a professional context.
- **Family details found on company sites were deliberately not recorded.** Eskimo's
  "our story" page names spouses, children and grandchildren. That is outside what a
  business counterparty would reasonably compile, so only professional tenure was taken
  from it.
- **No age was estimated for anyone.** Only observable proxies are recorded: founding years,
  career start years, and published tenure.

---

## Read-across to the remaining states

- **Work the state agriculture/health food-warehouse licence register first in each state.**
  It was worth more than every commercial directory combined in Georgia.
- **Expect the independent population to be small everywhere in this corridor.** Georgia
  yielded five from ~40 screened. Budget for depth per company rather than volume.
- **Alabama has a known lead already**: Gulf States Cold Storage Co. (Andalusia, Dothan),
  the Crisp family's sister company to Georgia Cold Storage.
- **The EPA RMP gap applies to all five states**, which is why the FOIA should be filed once
  and scoped to all of them.
- **Anticipate the same Secretary of State problem.** Several southeastern states front
  their business search with bot protection. Budget manual browser time per state.

---
---

# Pass 1 — Alabama, Tennessee, Arkansas and North Carolina research log

**Run date:** 2026-08-18
**Scope of this run:** `FIRST_PASS_STATE` extended to AL, TN, AR and NC. Same config, same
179-column schema, same confidence vocabulary, same scoring model and the same
anti-fabrication rules as the Georgia pass. Results appended to the existing workbook —
no tab was rebuilt and no Georgia row was touched.
**Workbook:** `cold-storage-targets-2026-08-18.xlsx` (6 tabs, unchanged structure)

---

## Headline result

| | Georgia (previous) | AL + TN + AR + NC (this run) | Workbook total |
|---|---|---|---|
| Qualified targets on `Targets` | 5 | **8** | **13** |
| Exclusion rows on `Excluded` | 38 | **24** | **62** |
| Sources on `Source_Log` | 28 | **36** | **64** |
| Manual follow-ups | 14 | **18** | **32** |
| Outreach briefs | 5 | **8** | **13** |

By state: **Arkansas 3** · **North Carolina 3** · **Tennessee 2** · **Alabama 0**.

Nothing scored 70+. The highest new score is **Batesville Cold Storage 62**, which is the
second-highest score in the whole workbook behind Thomasville's 64.

| Target | State | Score |
|---|---|---|
| Batesville Cold Storage (Frostyaire of Arkansas, Inc.) | AR | 62 |
| Kyrie Global, Inc. | NC | 58 |
| Arkansas Refrigerated Services, Inc. (ARS Solutions) | AR | 51 |
| Southern Belle Refrigerated | TN | 48 |
| Battleground Cold Storage | NC | 45 |
| FREZ-N-STOR, Inc. | AR | 42 |
| Port of Wilmington Cold Storage | NC | 41 |
| HPL / American Cold Storage | TN | 36 |

Contact coverage across the eight new targets: CONFIRMED main phone **6/8** (two are LIKELY
— Southern Belle is single-source from its own site, PWCS comes only from a trade directory
because the company publishes no number at all) · mailing address **8/8** · a named
principal with a title **6/8** · a published email that reaches a named individual **1/8**.

That last figure is the sharpest contrast with Georgia. Eskimo and Claxton between them
gave the Georgia pass nineteen published personal email addresses. Across these four states
exactly **one** company publishes a named person's address (Jim.Nussbaum@Battlegroundcold.com).

---

## Alabama returned zero targets, and that needs stating plainly

Alabama is the only state in either pass to produce nothing. This is a finding, not a gap in
the search — but unlike Georgia's "five is genuinely the number", Alabama's zero rests on
**two client parameters**, and both are the client's to relax:

- **Dothan Warehouse** (Dothan, Houston County) is the best-fitting independent cold storage
  company found in Alabama and would otherwise be a strong row. Third-generation family
  business, founded 1980 by the grandfather of the current president **Turner Jones**, who
  joined in 2010; 100% company-owned space; BRC certified across 1.3 million sq ft; 185,000
  sq ft refrigerated. It is excluded on `DEAL_SIZE_CEILING` alone, and not marginally:
  roughly **$45,000,000** invested in 300,000 sq ft of refrigerated and frozen space, an
  $8M expansion in 2022 and a further $5.2M / 120,000 sq ft expansion announced in December
  2024, with revenue up tenfold since 2010. Succession is also absent — the third generation
  is already in post. Consistent with the Georgia pass's exclusion of Porter Logistics.
- **Gulf States Cold Storage Co.** (Andalusia, Dothan) — the lead the Georgia handoff flagged
  as "strong" — is excluded on `FACILITY_COUNT_MAX`, exactly as its Georgia sister company
  was. Gulf States alone runs Andalusia AL, Dothan AL and Shreveport LA (bought 2007) plus a
  Port of Savannah operation, and sits inside a Crisp-family group of seven or more
  warehouses once Georgia Cold Storage's four sites and Georgia Packing, LLC are counted.
  These two companies should be re-opened **together** or not at all.

Alabama is not entirely absent from the `Targets` tab: **Arkansas Refrigerated Services**
operates a cold/freezer facility in **Troy, Alabama** alongside its Fort Smith site.

Everything else with cold capacity in Alabama is Americold (five sites), Lineage (three),
AGRO Merchants (→ Americold), MTC Logistics, or Vertical Cold Storage, which bought Dothan
Warehouse's 109,000 sq ft frozen building in August 2024. The one remaining independent —
Tuscaloosa Cold Storage & Warehouse — publishes roughly 8,800 sq ft of freezer space, well
below `MIN_FACILITY_SIZE`, and at least one directory marks it closed.

---

## The Georgia method's most valuable source does not exist in any of these four states

The Georgia handoff's first instruction was: *find the state food-warehouse licence register
before touching anything else.* That was worked first in each of the four states. **None of
them publishes one.** Each state licences food warehouses; none makes the register public.

| State | Programme owner | What is actually public |
|---|---|---|
| **AL** | ADPH Food, Milk & Lodging — Manufactured Food Processing | Retail food service **scores only**, administered by county health departments. No wholesale warehouse register. The separate host `foodscores.state.al.us` fails TLS over HTTPS and returns 503 over HTTP — it appears decommissioned. |
| **TN** | TDA Consumer & Industry Services — Food Warehouse licence | Nothing. TDA publishes six interactive datasets including **licensed granaries** — but not licensed food warehouses. Licence data sits behind the Trace First CoreOne portal, which is for licence holders. |
| **AR** | ADH Food Protection — Wholesale/MFG Foods | A public inspection portal that is **retail-only**. Queried across nine keyword sweeps; every result was a restaurant, school kitchen, convenience store or ice-cream franchise. None of Arkansas Refrigerated Services, Frez-N-Stor or Batesville Cold Storage appears in it. |
| **NC** | NCDA&CS Food & Drug Protection Division | Nothing. The Food Program page describes warehouse inspection and meat-and-poultry handler registration but links no list, database or file. |

One Arkansas-specific warning worth recording: **the ADH portal matches establishment names
phonetically, not literally.** A search for `REFRIGERAT` returns `RIVERSIDE`, `RIVERCREST`
and `REFRESHMENTS`. Keyword sweeping that register is not reliable even for retail.

Public records requests for all four registers are raised as **Manual_Followups #1**, with
the specific programme owner and contact for each state. This is the single highest-value
manual action for this pass — it is the difference between a universe built on a government
list and one built on advertiser-funded directories.

---

## What replaced it: FMCSA SAFER

The most useful government source in this pass was **FMCSA's SAFER Company Snapshot**
(`https://safer.fmcsa.dot.gov/`). For any cold storage company that also holds motor carrier
or broker authority, it returns exactly the fields the missing state registers would have:
federally filed legal name, registered DBA, physical address, mailing address, telephone
number, operating status, MCS-150 filing date, operating authority and fleet size.

It produced three confirmations that no other source could give:

- **KYRIE GLOBAL INC.**, USDOT 1080699 — 2815 Firestone Drive, Greensboro NC 27406;
  (336) 458-0157; mailing PO Box 36139, Greensboro NC 27416; MCS-150 last filed 16 Dec 2002.
  The phone matches the company's own site exactly, which is what promotes it to CONFIRMED.
- **ARKANSAS REFRIGERATED SERVICES INC**, USDOT 2546452, **DBA ARS SOLUTIONS** — 24 North D
  Street, Fort Smith AR 72901; (479) 783-1006; PO Box 2554, Fort Smith AR 72902; MC-882910,
  FF-12872. The registered DBA is a fact available nowhere else.
- **ARS LOGISTICS LLC**, USDOT 2947814 — 2821 Alliance Place Suite 2, Springdale AR 72764;
  (479) 750-4133; MC-997932; 14 power units, 13 drivers. This is what established that the
  ARS group spans at least two entities in two cities, which materially changes the deal
  perimeter.

**Recommendation for future passes: work SAFER immediately after the state register.** It is
free, it is a federal filing rather than a directory, and cold storage operators very often
hold carrier or broker authority. It returned NO RECORD for Frez-N-Stor, Frostyaire of
Arkansas, Southern Belle Refrigerated, Dothan Warehouse, Battleground Cold Storage and Port
of Wilmington Cold Storage — so it is a supplement, not a substitute.

---

## The one source that consistently beat everything else on contact data

The **Refrigerated & Frozen Foods Warehouse Guide** listing detail pages — fetched at the
robots.txt `Crawl-delay: 10` — gave an independently sourced address and phone number for six
companies, and were the *only* source of a telephone number for **Port of Wilmington Cold
Storage**, which publishes none anywhere on its own website. They also resolved what looked
like an address conflict at Dothan Warehouse: the directory's 3570 Westgate Pkwy is the
frozen facility sold to Vertical Cold Storage in 2024, and 980 Murray Road is the operating
address. In the Georgia pass this source was written up as useful only for cross-validation.
In these four states, cross-validation was most of its value again — but the PWCS number
alone justified the crawl.

---

## What was blocked

All four Secretary of State searches were blocked, exactly as the Georgia handoff predicted:

| | |
|---|---|
| **NC SoS** | HTTP 403 behind a Cloudflare interstitial; `robots.txt` itself 404s. Not bypassed. |
| **TN SoS** | Page loads but is fronted by a Cloudflare Turnstile challenge. Not bypassed. |
| **AR SoS** | Neither `arc-sos.state.ar.us` nor `arcorp.sos.arkansas.gov` resolved from this session. |
| **AL SoS** | `www.sos.alabama.gov` did not complete a TLS connection. |

Consequence: `entity_status`, `officers_from_sos_filing` and registered agent are `NOT FOUND`
for all eight new targets, and for three companies (Batesville, Kyrie Global, Southern Belle)
the **only** individual name or founding date available comes from a third-party aggregator
rather than a filing — recorded as `INFERRED`, never higher, per the Georgia convention.

**EPA RMP is unchanged.** The Georgia finding was re-confirmed rather than re-tested: the
Public Data Tool is still offline, ECHO still exposes no RMP service, Envirofacts still
reports `rmp_facility` unavailable, FRS still returns empty. `ammonia_charge_lbs`,
`rmp_program_level`, `rmp_last_filed` and `rmp_5yr_accidents` are `NOT FOUND` for all eight.
Arkansas Refrigerated Services is the one company that publishes running ammonia, so it is
the one row carrying `psm_applicable = Y / INFERRED`, reasoned from 3.6 million cu ft and a
960,000 lb blast capacity rather than from a filing.

Also blocked or dead, and logged so they are not re-tested:

- **EPA FRS as a NAICS 493120 universe source** — tested deliberately as a possible substitute
  for the missing state registers. It fails: `frs_naics` filtered to 493120 returns only
  programme cross-reference rows with no names or addresses, and `frs_facility_site` /
  `frs_program_facility` **silently ignore** a `naics_code` path filter and return unrelated
  facilities. Do not re-test without a working join.
- **FDA Data Dashboard** — the documented `/ora/api/` path 301-redirects to `/oii/api/`, which
  then 404s for every endpoint tried.
- **CarrierSource** — Cloudflare 403 to both direct requests and the fetch tool.
- **frozen-goods.com** — every state page returns a WordPress error and HTTP 500.
- **compasscold.com** — JavaScript CAPTCHA redirect. Compass is excluded on deal size anyway.
- **alabamanewscenter.com** — 403 to automated requests; the same announcement was read on
  madeinalabama.com instead.

---

## Directory sources that turned out to be worthless, and are worth not repeating

- **Leonard's Guide** cold storage category, which had some value in Georgia, returns
  *"There are no companies in this category"* for Alabama, Arkansas **and** North Carolina,
  and exactly one paid listing for Tennessee. It is an advertiser directory, not a census.
- **FleetOwner's Public Refrigerated Warehousing Directory** returns between two and four
  entries per state, every one of them Americold, US Cold Storage or Interstate Warehousing.
  It surfaced no independent operator not already found. Useful only as negative evidence.

The consequence is worth being explicit about: with no state register, a nearly empty
Leonard's Guide and a FleetOwner directory that lists only the majors, **the AL/TN/AR/NC
universe rests on the GCCA 2021 PDF, the RFF Warehouse Guide and targeted search**. Georgia's
universe had a government list underneath it. These four do not. That is the main reason
Manual_Followups #1 is ranked first.

---

## Data-quality notes specific to these four states

- **Three companies publish figures that contradict their own other pages.** Arkansas
  Refrigerated Services publishes both "twenty-one shipping docks" and "16 dock doors with 4
  shipping and receiving docks", and states its blast capacity as 960,000 lbs "every 24 hours"
  in one place and "at 36 hour intervals" in another — a 50% difference in what the asset can
  earn. Battleground Cold Storage prints "3500 Old Battleground **Ave.**" on its Location page
  and "3500 Old Battleground **Rd.**" in its footer. All three are recorded as `CONFLICT`
  rather than reconciled by assumption.
- **Two companies publish named leadership but no way to reach them.** Port of Wilmington
  Cold Storage publishes four named staff with full biographies and **no telephone number and
  no email address anywhere** — only a web form. FREZ-N-STOR publishes a six-person C-suite
  by name and exactly one mailbox, a sales alias.
- **Two Greensboro brands share one street address.** Kyrie Global, Inc. and Cold World
  Storage both trade from 2815 Firestone Drive with separate phone numbers and separate
  domains. They are near-certainly the same ownership; nothing published says so. This is the
  same shape of problem as the three Forest Park web presences in the Georgia pass, and it was
  handled the same way — one target row, the affiliate recorded on it, and a follow-up raised.
- **Websites are old.** Batesville Cold Storage has carried an "under construction" notice and
  a 2016 copyright for a decade. Arkansas Refrigerated Services carries a 2017 copyright and a
  LinkedIn link that resolves to `#`. Port of Wilmington Cold Storage's copyright reads 2018
  and its news archive stops in January 2017. Read as succession signal, these are the three
  strongest in the pass — and two of the three are the two highest-scoring Arkansas rows.
- **Memphis was handled as the handoff instructed.** No target sits in the Memphis metro.
  Jackson TN is ~80 miles away and Martin TN ~130 miles, so the `DEPRIORITIZE_METROS`
  deduction was **not** applied to either — and the reason is stated on both rows. The
  companies that would have taken it (FW Logistics ×2, Easley Transportation, Memphis Cold
  Storage) are excluded on other grounds, with the metro noted.

---

## Where the client should spend manual effort

Ranked. Full detail on the `Manual_Followups` tab, which now carries 32 items across both passes.

1. **File the four state public records requests** for the wholesale food warehouse registers.
   This is the biggest structural difference between this pass and Georgia, and it is fixable.
2. **File the EPA FOIA** — unchanged from Georgia, now covering eight more facilities.
3. **Verify facility square footage for four targets.** Batesville, Battleground, Kyrie Global
   and PWCS publish no square footage at all, so `MIN_FACILITY_SIZE` is unverified for half the
   new sheet. Two of those four are the top two scores. Four phone calls.
4. **Resolve who owns Port of Wilmington Cold Storage** — the company calls Chuck McCarthy
   President and CEO; NC Commerce announced USA InvestCo as developer; the building sits on
   state port land. Recorded as `CONFLICT`.
5. **Run the Secretary of State searches manually** in all four states — closes the largest
   structured gap and upgrades three `INFERRED` owner names.
6. **One call to Batesville Cold Storage, (870) 698-2288.** Highest new score, and a single
   call settles the size, the refrigerant, the owner's identity and whether the 45-employees-
   across-all-locations figure means a second site exists.
7. **One email to Jim.Nussbaum@Battlegroundcold.com.** The only published route to a named
   principal in the entire pass, and the shortest path to a decision-maker on the sheet.

---

## Judgement calls made, and why

- **Alabama was left at zero rather than padded.** Dothan Warehouse would have been the
  state's headline row, and it was excluded on deal size alone. Including it would have meant
  putting a company with roughly $45M of recent capital investment and a third generation
  already in post onto a sheet screened for owner-operators inside a $5M ceiling. The Georgia
  pass excluded Porter Logistics on the same reasoning at a smaller size. Recorded on
  `Excluded` in full detail so the client can reverse the call in one step.
- **Gulf States Cold Storage was excluded to match Georgia Cold Storage.** The Georgia
  handoff called it a "strong lead" for Alabama. On examination it is three-to-four facilities
  in its own right and part of a seven-plus warehouse family group. Excluding the Georgia
  parent at four sites while admitting the Alabama sister at three would be inconsistent.
  Both are flagged to re-open together.
- **Two rows were kept despite low conviction, on the Georgia precedent.** HPL scores 36 and
  Port of Wilmington 41. HPL's owner bought the business four years ago and is expanding it —
  there is no seller signal at all. It is on the sheet because it *qualifies* on the stated
  criteria, which is exactly how Hiemal Cold Storage was treated in Georgia. If the client
  wants a quality floor, HPL is the first row to drop.
- **Five of the eight new targets are probably above the $5M ceiling**, and all five were kept
  with the concern stated in `disqualifiers` rather than dropped — the same treatment given to
  Claxton and Eskimo. **This is still the client's open decision from the Georgia pass** and it
  now affects more than half the workbook. It is the single most consequential unanswered
  question in front of this project.
- **No email address was constructed for anyone.** FREZ-N-STOR was the temptation: six named
  executives and a known domain. But the company publishes exactly one address — a sales alias
  — and one group address establishes a domain, not a personal-address pattern. The
  `Inferred_Contacts` tab records that reasoning explicitly for all eight companies. Nothing
  was inferred in this pass; every address on `Targets` is one the company published itself,
  and the role and group addresses are labelled as such.
- **No name was invented where none exists.** Arkansas Refrigerated Services and Southern
  Belle Refrigerated both state they are family-owned and neither names a single individual
  anywhere. Both `owner_principal_name` fields say `NOT FOUND`, with the reason recorded.
- **Aggregator data was never promoted above INFERRED.** Three facts in this pass exist only
  in Manta/Buzzfile-class sources: the Frostyaire CEO name, Kyrie Global's Secretary and
  business start date, and Southern Belle's 2011 establishment date and differing entity
  spelling. All three are `INFERRED` and all three are on `Manual_Followups`.
- **`R.E. Butts` is recorded exactly as HPL writes it.** The company publishes only the
  initials. No fuller first name was found and none was guessed.
- **The `Excluded` tab's second column is still headed `ga_locations_seen`.** The handoff said
  to match the existing header row exactly rather than rebuild the schema, so the header was
  left alone and non-Georgia locations are written into it prefixed with a state code
  (`AL: Dothan (980 Murray Road)`). Renaming the column is a one-line change if the client
  would rather have it read `locations_seen`.

---

## Read-across to any further work

- **Do not expect a state licence register outside Georgia.** Georgia's Department of
  Agriculture search is the outlier in this corridor, not the norm. Budget a public records
  request per state and a lead time in weeks.
- **Work FMCSA SAFER as the second source in every state.** Free, federal, and it gives legal
  name, DBA, both addresses and a filed phone number for any operator with carrier or broker
  authority.
- **The independent population is small everywhere and getting smaller.** Georgia yielded five
  from ~40 screened; these four states yielded eight from a similar screen across four times
  the geography. Two of the independents that would have qualified were bought during the
  window this data covers — Dothan Warehouse's frozen building went to Vertical Cold Storage in
  August 2024, and American Cold Storage went to High Point Logistics in July 2021. The
  consolidators are moving faster than this search is.
- **The best remaining signal is a stale website attached to a long-lived company.** It found
  Thomasville in Georgia and it found Batesville and Arkansas Refrigerated Services here.
