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
