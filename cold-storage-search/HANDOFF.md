# HANDOFF — Southeast cold storage acquisition search

**Last updated:** 2026-08-18 · **Branch:** `claude/cold-storage-pass-1-states-4uz7ai`
**Status:** Pass 1 complete for all five states (GA, AL, TN, AR, NC). Client has ruled on the deal-size ceiling (see §6). Records requests drafted and ready to send (see `pass1-southeast/records-requests/`). Pass 2 (tri-state) not started and must not be run until explicitly requested.

---

## 1. Where things stand

| | |
|---|---|
| **Done** | Pass 1 · **Georgia** (5 targets) and Pass 1 · **Alabama, Tennessee, Arkansas, North Carolina** (8 targets). Workbook totals: 13 targets, 62 exclusion rows, 64 sources, 32 manual follow-ups, 13 outreach briefs. |
| **Next** | Send the five records requests in `pass1-southeast/records-requests/` — but read that folder's README first: **AL, TN and AR all restrict public records to in-state requesters.** Then the four verification calls (Manual_Followups #3). |
| **Not started** | Pass 2 tri-state (NY/PA/CT/NJ counties). Do **not** begin without an explicit instruction. |
| **Deliverables** | `pass1-southeast/cold-storage-targets-2026-08-18.xlsx` (6 tabs, 179 cols on `Targets`), `pass1-southeast/research-log.md` (both passes) |
| **Git** | Georgia commit `f5519c7`; carryover commit `1423f75`; AL/TN/AR/NC appended on `claude/cold-storage-pass-1-states-4uz7ai`. |

### Results by state

| State | Targets | Best score |
|---|---|---|
| Georgia | 5 | Thomasville Cold Storage **64** |
| Arkansas | 3 | Batesville Cold Storage **62** |
| North Carolina | 3 | Kyrie Global, Inc. **58** |
| Tennessee | 2 | Southern Belle Refrigerated **48** |
| **Alabama** | **0** | — see §6.5 |

Full ranking: Thomasville 64 · Batesville 62 · Kyrie Global 58 · Arkansas Refrigerated Services 51 · Claxton 49 · Eskimo 49 · Southern Belle 48 · Battleground 45 · Frez-N-Stor 42 · Port of Wilmington 41 · Dry & Cold 40 · HPL 36 · Hiemal 28. **Nothing scored 70+ in either pass.**

Contact coverage across all 13: CONFIRMED main phone 11/13 · mailing address 13/13 · a named principal with a title 11/13 · an email that reaches a named individual **3/13**.

---

## 2. The method, revised by what the second pass learned

**(a) The state food-warehouse licence register — but only Georgia has one.** In Georgia the Department of Agriculture register produced universe *and* government-sourced phone numbers *and* a named contact per facility in one pass. **All four remaining states were checked first, and none publishes an equivalent.** Each state licences food warehouses; none makes the register public.

```
GA (works)  : POST https://www.forms.agr.georgia.gov/LicenseSearch/LicenseReport/LicenseSearchGrid
              ProgramID=104, companyName=<keyword>, pageSize=1000
              Returns Company, Contact, Address, City, County, Phone, Licence, Email
AL          : ADPH Food, Milk & Lodging / Manufactured Food Processing — retail food SCORES only.
              foodscores.state.al.us fails TLS on HTTPS, 503 on HTTP; appears decommissioned.
TN          : TDA Consumer & Industry Services — publishes licensed GRANARIES, not food warehouses.
              Licence data sits behind the Trace First CoreOne holder portal.
AR          : ADH Food Protection portal is RETAIL-only and matches names PHONETICALLY
              (a search for REFRIGERAT returns RIVERSIDE). No AR cold store appears in it.
NC          : NCDA&CS Food & Drug Protection — inspects warehouses, links no list at all.
```
Public records requests for all four are `Manual_Followups #1`, with the programme owner and contact for each. **File these before any further state work.**

**(b) FMCSA SAFER is the best available substitute — work it second in every state.**
`https://safer.fmcsa.dot.gov/query.asp` (POST `searchtype=ANY&query_type=queryCarrierSnapshot&query_param=NAME&query_string=<name>`; a keyword hit returns a select page whose link carries `query_param=USDOT&query_string=<dot>`). For any operator with carrier or broker authority it returns federally filed legal name, **registered DBA**, physical address, mailing address, phone, operating status, MCS-150 date and fleet size. It confirmed Kyrie Global, Arkansas Refrigerated Services (and its DBA "ARS Solutions") and ARS Logistics LLC. It returned NO RECORD for six others — a supplement, not a substitute.

**(c) GCCA 2021 published directory PDF.** Fully mined for all five states. Extraction for AL/AR/TN/NC is banked in `carryover/`. The gated directory at gcca.org needs a login and was not used.
Reproduction detail: `https://www.gcca.org/legacy-system/coldfactmagazine/0710_GCCA%20ColdFacts_RWL%20Showcase%20Directory%20Insert%202021_FINAL_lowres_091321.pdf`, 32 pages, four columns per page, crop by x-coordinate `(28,167) (167,302) (302,438) (438,605)` on 612 pt pages.

**(d) Refrigerated & Frozen Foods Warehouse Guide.** `robots.txt` permits `/directories/` at `Crawl-delay: 10` — honour it. **Fetch the listing DETAIL pages, not just the index**: they carry address and phone, and they were the *only* source of a phone number for Port of Wilmington Cold Storage, which publishes none on its own site.

**(e) Then, per candidate:** company website (about/contact/services/blog — the blog is where ownership often surfaces), local and trade press for ownership, WordPress `?rest_route=/wp/v2/pages&per_page=100` where the site runs WordPress (this pulled all 20 ARS pages in one request), OSM Nominatim for lat/lng (1.5 s apart, identifying User-Agent).

---

## 3. Known blocks — do not re-litigate these

| Source | Status | Action |
|---|---|---|
| **EPA RMP** | **Unavailable by every route**, re-confirmed in the second pass. Public Data Tool offline; ECHO has no RMP service; Envirofacts `rmp_facility` unavailable; FRS `pgm_sys_acrnm=RMP` empty. | Don't re-test. `ammonia_charge_lbs`, `rmp_program_level`, `rmp_last_filed`, `rmp_5yr_accidents` are `NOT FOUND` everywhere. FOIA is follow-up #2. |
| **EPA FRS as a NAICS 493120 universe** | **Fails.** `frs_naics` filtered to 493120 returns programme cross-reference rows with no names or addresses; `frs_facility_site` and `frs_program_facility` **silently ignore** a `naics_code` path filter and return unrelated firms. | Don't re-test without a working join. |
| **FDA Data Dashboard** | `/ora/api/` 301s to `/oii/api/`, which 404s on every endpoint. | Don't re-test. |
| **Secretary of State — all five states** | GA, NC: Cloudflare 403. TN: Cloudflare Turnstile. AR: host does not resolve. AL: TLS failure. | Do not bypass. Manual browser job, ~10 min per state. Follow-up #5. |
| **USDA FSIS** | Akamai 403 on the MPI CSV and establishment pages. | Manual browser download. |
| **CarrierSource** | Cloudflare 403 to both direct fetch and the fetch tool. | — |
| **frozen-goods.com** | Every state page returns HTTP 500 (WordPress error). | Dead; indexed content only. |
| **compasscold.com** | JavaScript CAPTCHA redirect. | Company is excluded on deal size anyway. |
| **alabamanewscenter.com** | 403 to automated requests. | Same releases are on madeinalabama.com. |
| **Bizapedia / OpenCorporates** | Paywall / 403. | Never treat a search-engine or aggregator summary as better than INFERRED. |
| **GCCA live directory** | Member login. | Not used. 2021 PDF only. |
| **SQF / BRCGS / AIB directories** | Deferred, not blocked. | Worth doing once for all 13 targets — follow-up #14. |

### Directories that are not worth the time
- **Leonard's Guide** cold storage category: *"There are no companies in this category"* for AL, AR **and** NC; one paid listing for TN. Advertiser directory, not a census.
- **FleetOwner PRW Directory**: two to four entries per state, all Americold / US Cold Storage / Interstate Warehousing. Negative evidence only.

---

## 4. Named exclusions already applied across all five states

Americold · Lineage · US Cold Storage · AGRO Merchants (→ Americold) · Cloverleaf (→ Americold) · Burris · NewCold · Interstate Warehousing (Tippmann) · FW Logistics · MTC Logistics · H&M Bay · GXO · ID Logistics · Matson · Goggin · East Coast Warehouse · Vertical Cold Storage (Platform Ventures) · Arcadia Cold · Envision Cold · Agile Cold · MEDLOG · CJ Logistics · Bonded Logistics (NC, 8 sites) · Porter Logistics.

**Lead-generation / broker sites deliberately NOT built into target rows** (same pattern, twice): `atlantacoldstorage.org` in Georgia and **Palisades Logistics**, which markets AL/NC/TN capacity — including a Dothan facility whose published breakdown matches Dothan Warehouse's own figures.

---

## 5. Conventions to keep consistent

- **Schema:** 179 columns on `Targets`, every substantive field paired with `_src` and `_conf`. Read the header row and match it exactly — don't rebuild it. `scripts/append_al_tn_ar_nc.py` is the working example of an append that does this.
- **Confidence:** `CONFIRMED` (government filing, company's own site, person's own LinkedIn) · `LIKELY` (multiple consistent secondary sources) · `INFERRED` (must be explained) · `CONFLICT` (record both values). **Aggregators — Manta, Buzzfile, ZoomInfo, RocketReach — are never better than INFERRED**, even when they are rendering a real state filing.
- **`NOT FOUND` is the answer** when nothing was found. Never leave blank, never fill with a plausible value.
- **Never construct a phone number or email.** Pattern-inferred emails go on `Inferred_Contacts` only, never on `Targets` — and one group address does **not** establish a personal-address pattern (see the FREZ-N-STOR row: six named executives, one sales alias, nothing inferred). No personal mobiles unless the *company itself* publishes them in its own staff directory.
- **No ages. No family details.** Founding years, career start years and published tenure only.
- **Scoring:** succession 0–30 · operational upside 0–25 · deal feasibility 0–20 · market quality 0–15 · risk 0 to −20. Show the component breakdown in `score_rationale`. Colour `priority_score`: green 70+, yellow 40–69, grey <40.
- **`DEPRIORITIZE_METROS`:** apply the deduction and state the reason; do not exclude. Memphis-adjacent towns were checked in this pass — Jackson TN (~80 mi) and Martin TN (~130 mi) are **not** in the metro and were not deducted, and the rows say so.
- **Batch size 25**, write to disk after each batch.
- **`Excluded` tab column 2 is still headed `ga_locations_seen`.** Non-Georgia values are written into it prefixed with a state code. Rename it if the client prefers `locations_seen`.

---

## 6. Judgement calls — one now ruled, four still open

**RULED 2026-08-18 — `DEAL_SIZE_CEILING` is guidance, not a hard rule.** The client has confirmed
that the seven targets likely above $5,000,000 (Claxton, Eskimo, Arkansas Refrigerated Services,
Southern Belle, Frez-N-Stor, Port of Wilmington, HPL) **stay on `Targets`** with the concern
recorded in `disqualifiers`, exactly as they are. Do not drop them, and do not re-ask this
question. Note what this does **not** decide: Dothan Warehouse remains excluded, because it fails
the ceiling by an order of magnitude (~$45M of recent capital investment) rather than marginally.
Re-opening it needs a specific new ceiling figure from the client, not this ruling.

Still open:

1. ~~The $5M ceiling.~~ **Ruled — see above.**
2. **`FACILITY_COUNT_MAX = 3` is holding back the two best-fitting family businesses found in either pass.** **Georgia Cold Storage Co.** (Crisp family since the 1960s, 4 GA sites) and its Alabama sister **Gulf States Cold Storage Co.** (Andalusia, Dothan, Shreveport + a Savannah operation) are one family's business and must be re-opened together or not at all. **Atlanta Bonded Warehouse** (9 sites, family-run) is the same call.
3. **A quality floor would drop three rows.** Hiemal 28, HPL 36 and Port of Wilmington 41 are on the sheet because they qualify on the stated criteria, not because the evidence supports pursuing them. HPL in particular has an owner who *bought* the business in 2021 and is expanding it.
4. **Captive test applied consistently.** Claxton (owned by Crider Foods) and HPL/American Cold Storage (owned by the owner of Butts Foods) were both **kept**, because both serve third-party product. Warehouses serving only their parent's product were excluded.
5. **Alabama returned zero, and it rests on the two parameters above.** **Dothan Warehouse** — third-generation family business, Turner Jones President, BRC across 1.3M sq ft, 185,000 sq ft refrigerated — is excluded on deal size alone (~$45M of recent capital investment, revenue up 10× since 2010). **Gulf States Cold Storage** is excluded on facility count. Relax either parameter and Alabama has targets; leave both and it does not.

---

## 7. Files

```
cold-storage-search/
├── HANDOFF.md                                   this file
├── carryover/
│   ├── gcca-2021-members-AL-AR-TN-NC.json       GCCA 2021 extraction, 55 entries
│   └── rff-warehouse-guide-AL-TN-AR-NC.txt      33 RFF listing URLs
└── pass1-southeast/
    ├── cold-storage-targets-2026-08-18.xlsx     6 tabs, 13 targets
    ├── research-log.md                          both passes, Georgia then AL/TN/AR/NC
    ├── raw-gda-food-establishment-universe.json Georgia licence register raw pull
    ├── records-requests/                        five drafted filings, ready to send
    │   ├── README.md                            STANDING WARNING - read before sending
    │   ├── 01-epa-rmp-foia.md                   no standing issue - send first
    │   ├── 02-north-carolina-ncdacs.md          no standing issue - send now
    │   ├── 03-alabama-adph.md                   AL residents only; courtesy version included
    │   ├── 04-tennessee-tda.md                  TN citizens only; courtesy version included
    │   └── 05-arkansas-adh.md                   AR citizens/registered entities; courtesy version included
    └── scripts/
        ├── build_targets.py                     Georgia Targets tab
        ├── build_tabs2.py / build_tabs3.py      Georgia supporting tabs
        └── append_al_tn_ar_nc.py                AL/TN/AR/NC append (idempotent from a clean book)
```
