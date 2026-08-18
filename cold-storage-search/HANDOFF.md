# HANDOFF — Southeast cold storage acquisition search

**Last updated:** 2026-08-18 · **Branch:** `claude/southeast-food-acquisition-3j71a0`
**Status:** Pass 1 Georgia complete and awaiting client sign-off. AL, TN, AR, NC not started. Pass 2 (tri-state) not started and must not be run until explicitly requested.

---

## 1. Where things stand

| | |
|---|---|
| **Done** | Pass 1 · Georgia. 5 qualified targets, 38 exclusion rows, 28 sources logged, 14 manual follow-ups. |
| **Next** | Pass 1 · Alabama, Tennessee, Arkansas, North Carolina — same config, same schema, append to the same workbook. |
| **Not started** | Pass 2 tri-state (NY/PA/CT/NJ counties). Do **not** begin without an explicit instruction. |
| **Deliverables** | `pass1-southeast/cold-storage-targets-2026-08-18.xlsx` (6 tabs, 179 cols on `Targets`), `pass1-southeast/research-log.md` |
| **Git** | Commit `f5519c7` exists locally. **The push to origin was blocked by a permission rule** — retry `git push -u origin claude/southeast-food-acquisition-3j71a0` once `git push` is allowed in settings. |

### Georgia result
Thomasville Cold Storage 64 · Claxton Cold Storage 49 · Eskimo Cold Storage 49 · Dry & Cold Storage 40 · Hiemal Cold Storage 28. Nothing scored 70+.
Contact coverage: CONFIRMED main phone 5/5 · mailing address 5/5 · principal email 2/5 · published direct dial 1/5.

---

## 2. The method that worked — reuse it in this order

**(a) The state food-warehouse licence register is the highest-value source.** In Georgia it produced universe *and* government-sourced phone numbers *and* a named contact per facility, in one pass. Find the equivalent in each remaining state before touching anything else.

Georgia's mechanics, as a template for what to look for:
```
Program list : GET  https://www.forms.agr.georgia.gov/LicenseSearch/CompanyDropdown/RemoteDataSource_GetCompanies
Search grid  : POST https://www.forms.agr.georgia.gov/LicenseSearch/LicenseReport/LicenseSearchGrid
               ProgramID=104 ("Food Safety - Food Establishment Licenses")
               companyName=<keyword>&page=1&pageSize=1000&skip=0&take=1000
Returns      : Company, Contact, Address, City, State, Zip, County, Phone,
               License, IssueDate, ExpirationDate, Email
```
Keyword sweep that worked (31 terms, 2 s apart): `COLD STORAGE, COLD, FREEZER, FROZEN, REFRIGERAT, WAREHOUS, ICEHOUSE, LOGISTIC, DISTRIBUT, TERMINAL, STORAGE, CHILL, POLAR, ARCTIC, PACKING, 3PL, ICE, FRIGID, PENGUIN, SNOW, GLACIER, SUB ZERO, SUBZERO, TEMP, COOLER, FREEZE, TRANSFER, CHAIN, PERISH, QUICK FREEZE, BLAST`. The second half of that list produced almost nothing but retail ice houses in Georgia — run it, but don't expect much.

Starting points for the remaining states (verify; these are the programme owners, not confirmed endpoints):
- **AL** — Alabama Dept. of Public Health, Food Establishment Sanitation; ADAI for warehouses
- **TN** — Tennessee Dept. of Agriculture, Food Manufacturer/Warehouse licences
- **AR** — Arkansas Dept. of Health, Food Protection; ADA for warehouses
- **NC** — NCDA&CS Food & Drug Protection Division, food establishment registrations

If a state only offers the list by public records request, **log the request URL on `Manual_Followups` and move on** — do not substitute a guess.

**(b) GCCA 2021 published directory PDF.** Already mined for all four remaining states — see §4. The gated directory at gcca.org requires a login and was not used; don't use it.
Reproduction detail if needed: `https://www.gcca.org/legacy-system/coldfactmagazine/0710_GCCA%20ColdFacts_RWL%20Showcase%20Directory%20Insert%202021_FINAL_lowres_091321.pdf`, 32 pages, four columns per page. Naive text extraction interleaves the columns into nonsense. Crop by x-coordinate: `(28,167) (167,302) (302,438) (438,605)` on 612 pt pages. AL/AR are on p19, GA p22, TN p28, NC around p27.

**(c) Refrigerated & Frozen Foods Warehouse Guide.** `robots.txt` permits `/directories/` with `Crawl-delay: 10` — honour it. The site's own state filter does not filter; walk the A–Z index instead. Already walked; the 33 listing URLs for AL/TN/AR/NC are in `carryover/`. **Caveat: the walk capped at 5 pages per letter, so letters with many entries (notably L) may be incomplete.** Detail pages carry only name, address and phone — its real value is cross-validation.

**(d) Then, per candidate:** company website (about/contact/services pages), local and trade press for ownership, LoopNet/Crexi for building specs and on-market status, OSM Nominatim for lat/lng (1.5 s apart, identifying User-Agent).

---

## 3. Known blocks — do not re-litigate these

| Source | Status | Action |
|---|---|---|
| **EPA RMP** | **Unavailable by every route.** Public Data Tool offline; ECHO has no RMP service (`rmp_rest_services.get_facilities` → 404); Envirofacts `rmp_facility` → "table is not available"; FRS `pgm_sys_acrnm=RMP` → empty. | Don't re-test. `ammonia_charge_lbs`, `rmp_program_level`, `rmp_last_filed`, `rmp_5yr_accidents` are `NOT FOUND` everywhere. Where a company publishes ammonia use, mark `psm_applicable` Y/**INFERRED** and say why. FOIA is raised as follow-up #1. |
| **Secretary of State** | GA blocked by Cloudflare 403. Expect the same in other southeastern states. | Do not bypass. Log per-state on `Manual_Followups`. |
| **USDA FSIS** | Akamai 403 on the MPI CSV and establishment pages. | Manual browser download. |
| **Bizapedia** | $199/yr paywall. | Never treat a search-engine summary of a paywalled page as better than INFERRED. |
| **OpenCorporates** | 403. | — |
| **GCCA live directory** | Member login. | Not used. 2021 PDF only. |
| **SQF / BRCGS / AIB directories** | Deferred, not blocked. | Worth doing for all states at once. |

---

## 4. Head start already banked for the remaining states

`carryover/gcca-2021-members-AL-AR-TN-NC.json` and `carryover/rff-warehouse-guide-AL-TN-AR-NC.txt`.

**Independent candidates already surfaced — start here:**

| State | Candidate | Notes |
|---|---|---|
| AL | **Gulf States Cold Storage Co.** — Andalusia + Dothan | Crisp family sister company to Georgia Cold Storage Co. Surfaced during the GA pass. Strong lead. |
| AL | **Dothan Warehouse Freezer Storage** — Dothan | dothanwarehouse.com |
| AR | **Arkansas Refrigerated Services, Inc.** — Fort Smith | arkansasrefrigerated.com |
| AR | **Batesville Cold Storage** — Batesville | frostyaire.com |
| AR | **Frez-N-Stor, Inc.** — Springdale | fnscold.com |
| TN | **ACS Holdings, LLC / American Cold Storage** — Jackson | hpltn.com |
| NC | **Kyrie Global, Inc.** — Greensboro | kyrieglobal.com |
| NC | **Port of Wilmington Cold Storage** — Wilmington | pwcold.com — check ownership, likely institutionally backed |

**Already-known exclusions to apply immediately** (all appear in the remaining states): Americold, Lineage, US Cold Storage, AGRO Merchants (→ Americold), Burris, NewCold, Interstate Warehousing (Tippmann), FW Logistics, MTC Logistics (Baltimore, 4+ sites), H&M Bay (MD transport broker), GXO, ID Logistics, Matson.

**Memphis note:** `DEPRIORITIZE_METROS` includes Memphis. West Memphis AR and Arlington/Covington TN sit in that metro — apply the market-quality deduction and state the reason, do not exclude.

---

## 5. Conventions to keep consistent

- **Schema:** 179 columns on `Targets`, every substantive field paired with `_src` and `_conf`. Read the header row of the existing tab and match it exactly — don't rebuild it.
- **Confidence:** `CONFIRMED` (government filing, company's own site, person's own LinkedIn) · `LIKELY` (multiple consistent secondary sources) · `INFERRED` (must be explained) · `CONFLICT` (record both values).
- **`NOT FOUND` is the answer** when nothing was found. Never leave blank, never fill with a plausible value.
- **Never construct a phone number or email.** Pattern-inferred emails go on `Inferred_Contacts` only, never on `Targets`. No personal mobiles unless the *company itself* publishes them in its own staff directory (that carve-out was used once, for Eskimo, and the row says so).
- **No ages.** Founding years, career start years and published tenure only.
- **No family details** even when a company website volunteers them — Eskimo's "our story" page names spouses and children; only professional tenure was taken.
- **Scoring:** succession 0–30 · operational upside 0–25 · deal feasibility 0–20 · market quality 0–15 · risk 0 to −20. Show the component breakdown in `score_rationale`. Colour `priority_score`: green 70+, yellow 40–69, grey <40.
- **Batch size 25**, write to disk after each batch.

## 6. Judgement calls the client has not yet ruled on

1. **Georgia Cold Storage Co.** (Crisp family, since the 1960s) and **Atlanta Bonded Warehouse** (F. Joseph Keith) were excluded *purely* on facility count (4 and 9 sites). If the client relaxes `FACILITY_COUNT_MAX`, Georgia Cold Storage is the best-fitting company found in the state and should be promoted to `Targets`.
2. **Claxton was kept, not excluded as captive** — Crider Foods owns it, but it operates as a genuine PRW with third-party export business. Same test should be applied consistently in other states.
3. **Hiemal (score 28) was included** because it qualifies on the stated criteria, not because it is worth pursuing. If the client wants a quality floor, say so and it drops.
4. **Two of five Georgia targets are likely above the $5M ceiling** (Claxton, Eskimo). They were kept with the concern stated in `disqualifiers` rather than dropped. Confirm the client wants that treatment.
