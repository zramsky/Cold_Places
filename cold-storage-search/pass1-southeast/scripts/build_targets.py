# -*- coding: utf-8 -*-
"""Build the Pass 1 (Georgia) cold-storage acquisition prospecting workbook."""
import json, datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

RESEARCH_DATE = "2026-08-18"
OUT = "cold-storage-targets-%s.xlsx" % RESEARCH_DATE

NF = "NOT FOUND"

# ---- source shorthands -------------------------------------------------
S = {
 "ccs":      "https://www.claxtoncoldstorage.com/",
 "ccs_ct":   "http://www.claxtoncoldstorage.com/contact.html",
 "esk":      "https://www.eskimocold.com/",
 "esk_story":"https://www.eskimocold.com/our-story",
 "esk_svc":  "https://www.eskimocold.com/services",
 "esk_ct":   "https://www.eskimocold.com/contact",
 "tvc":      "https://thomasvillecold.com/",
 "loopnet":  "https://www.loopnet.com/Listing/600-Cassidy-Rd-Thomasville-GA/8316450/",
 "csa":      "https://coldstorageatlanta.com/",
 "hie":      "https://hiemalcold.com/cold-storage/",
 "gda":      "https://www.forms.agr.georgia.gov/LicenseSearch (GA Dept. of Agriculture licence search, program 104 'Food Safety - Food Establishment Licenses')",
 "gcca":     "https://www.gcca.org/legacy-system/coldfactmagazine/0710_GCCA%20ColdFacts_RWL%20Showcase%20Directory%20Insert%202021_FINAL_lowres_091321.pdf",
 "rff":      "https://www.refrigeratedfrozenfood.com/directories/2698-warehouse-guide",
 "herald":   "https://www.statesboroherald.com/local/business/a-different-kind-of-crider/",
 "royal4":   "https://www.royal4.com/wise-leaders/jim-warren-claxton-cold-storage-selects-wise-wms-3pl-system/",
 "jwli":     "https://www.linkedin.com/in/jim-warren-56021375/",
 "nominatim":"https://nominatim.openstreetmap.org/ (OpenStreetMap geocoder)",
 "gacold":   "https://www.gacold.com/warehouses",
 "iws":      "https://interstatewarehouse.com/",
 "bsw":      "https://www.bondedservice.com/",
 "agile_bw": "https://www.businesswire.com/news/home/20200204005620/en/Agile-Cold-Storage-Launched-by-Industry-Veterans-in-Partnership-with-AIMPERA-Capital-Partners-and-Continental-Grain-Company",
 "agile_era":"https://www.erapartners.com/agile-cold-storage-launched-by-industry-veterans-in-partnership-with-era-partners-and-continental-grain-company/",
 "abw":      "https://atlantabonded.com/",
 "porter":   "https://www.businesswire.com/news/home/20250317012356/en/Porter-Logistics-Expands-Services-to-Cold-Chain-Logistics-Offering-Comprehensive-Cold-Storage-Solutions-to-the-Atlanta-3PL-Market",
 "birdsong": "https://www.birdsongpeanuts.com/locations/",
 "waze_bws": "https://www.waze.com/live-map/directions/us/ga/sylvester/birdsong-warehouse-service-co-(sylvester-cold-storage)",
 "epa_rmp":  "https://www.epa.gov/rmp/how-access-risk-management-plan-information",
 "echo_ws":  "https://echo.epa.gov/tools/web-services",
 "envirofacts":"https://data.epa.gov/efservice/",
 "sos":      "https://ecorp.sos.ga.gov/BusinessSearch",
}

# =======================================================================
# TAB 1 : Targets
# =======================================================================
# Field spec: (field_name, provenance?)  provenance -> adds <name>_src and <name>_conf
FIELDS = [
 ("company_name", 1), ("dba_names", 1), ("website", 1), ("entity_type", 1),
 ("state_of_formation", 1), ("year_founded", 1), ("entity_status", 1),
 ("loc1_address", 1), ("loc1_city", 0), ("loc1_state", 0), ("loc1_county", 1), ("loc1_lat_lng", 1),
 ("loc2_address", 1), ("loc2_city", 0), ("loc2_state", 0), ("loc2_county", 1), ("loc2_lat_lng", 1),
 ("loc3_address", 1), ("loc3_city", 0), ("loc3_state", 0), ("loc3_county", 1), ("loc3_lat_lng", 1),
 ("facility_count", 1),
 ("est_sq_ft", 1), ("est_cubic_ft", 1), ("est_pallet_positions", 1), ("dock_door_count", 1),
 ("rail_served", 1), ("temp_capability", 1), ("blast_freeze", 1), ("year_built", 1),
 ("building_owned_or_leased", 1),
 ("refrigerant_type", 1), ("ammonia_charge_lbs", 1), ("rmp_program_level", 1),
 ("rmp_last_filed", 1), ("rmp_5yr_accidents", 1), ("psm_applicable", 1), ("certifications", 1),
 ("est_business_type", 1), ("business_type_evidence", 0), ("services_offered", 1),
 ("end_markets", 1), ("named_customers_if_public", 1),
 ("owner_principal_name", 1), ("owner_title", 1), ("owner_source", 0), ("co_owners", 1),
 ("officers_from_sos_filing", 1), ("key_ops_manager_name", 1), ("ownership_type", 1),
 ("generation_indicator", 1),
 ("main_phone", 0), ("main_phone_src", 0), ("main_phone_conf", 0),
 ("alt_phones", 1),
 ("owner_direct_phone", 0), ("owner_extension", 0),
 ("owner_direct_phone_src", 0), ("owner_direct_phone_conf", 0),
 ("best_number_to_call", 0), ("gatekeeper_notes", 0),
 ("owner_email", 0), ("owner_email_src", 0), ("owner_email_conf", 0),
 ("owner_linkedin", 1), ("mailing_address_for_letter", 1), ("best_contact_channel", 0),
 ("succession_signals", 1), ("tech_maturity_score", 1), ("market_supply_condition", 1),
 ("nearby_food_production", 1),
 ("priority_score", 0), ("score_rationale", 0), ("disqualifiers", 0),
 ("research_date", 0), ("sources_consulted", 0),
]

def row(d):
    """Expand a dict of {field: value | (value, src, conf)} into an ordered row."""
    out = []
    for name, prov in FIELDS:
        v = d.get(name, NF)
        if isinstance(v, tuple):
            val, src, conf = v
        else:
            val, src, conf = v, "", ""
        out.append(val)
        if prov:
            out.append(src if src else ("" if val in ("", None) else (src or NF)))
            out.append(conf if conf else "")
    return out

CONF_GOV = "CONFIRMED"

targets = []

# ---------------------------------------------------------------- CLAXTON
targets.append({
 "company_name": ("Claxton Cold Storage, LLC", S["ccs"], "CONFIRMED"),
 "dba_names": (NF, "", ""),
 "website": ("https://www.claxtoncoldstorage.com", S["ccs"], "CONFIRMED"),
 "entity_type": ("LLC", S["gda"]+" ; "+S["ccs"], "LIKELY"),
 "state_of_formation": ("GA", S["gda"], "LIKELY"),
 "year_founded": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "entity_status": (NF, S["sos"]+" (Cloudflare interstitial blocked automated access)", ""),
 "loc1_address": ("6424 Highway 301 South", S["ccs"]+" ; "+S["gda"], "CONFIRMED"),
 "loc1_city": "Claxton", "loc1_state": "GA",
 "loc1_county": ("Evans", S["gda"], "CONFIRMED"),
 "loc1_lat_lng": (NF, S["nominatim"]+" (no match returned for this rural highway address)", ""),
 "loc2_address": ("12319 South Highway 301", S["ccs"], "CONFIRMED"),
 "loc2_city": "Statesboro", "loc2_state": "GA",
 "loc2_county": ("Bulloch", "https://www.dnb.com/business-directory/company-profiles.claxton_cold_storage_llc.059c307368e8a1df6c1bc866ba244107.html (Statesboro GA is in Bulloch County)", "LIKELY"),
 "loc2_lat_lng": (NF, S["nominatim"], ""),
 "loc3_address": ("n/a - only 2 facilities", "", ""),
 "loc3_city": "", "loc3_state": "", "loc3_county": ("", "", ""), "loc3_lat_lng": ("", "", ""),
 "facility_count": ("2", S["ccs"], "CONFIRMED"),
 "est_sq_ft": ("~230,000 total (Claxton 120,000 ; Statesboro 65,000 frozen + 45,000 chill)", S["ccs"], "CONFIRMED"),
 "est_cubic_ft": ("2,000,000 (Claxton facility only; Statesboro not published)", S["ccs"], "CONFIRMED"),
 "est_pallet_positions": (NF, "", ""),
 "dock_door_count": ("39 refrigerated (22 Claxton + 17 Statesboro)", S["ccs"], "CONFIRMED"),
 "rail_served": (NF, "", ""),
 "temp_capability": ("multi-temp (freezer to -10F plus chill rooms)", S["ccs"], "CONFIRMED"),
 "blast_freeze": ("Y", S["ccs"]+" ('blast capacity for quick-freezing')", "CONFIRMED"),
 "year_built": (NF, "", ""), "building_owned_or_leased": (NF, "", ""),
 "refrigerant_type": ("ammonia", S["ccs"]+" ('100,000 square feet of -10F freezer space with ammonia refrigeration')", "CONFIRMED"),
 "ammonia_charge_lbs": (NF, S["epa_rmp"]+" - EPA RMP Public Data Tool is OFFLINE; no public source available", ""),
 "rmp_program_level": (NF, S["epa_rmp"], ""),
 "rmp_last_filed": (NF, S["epa_rmp"], ""),
 "rmp_5yr_accidents": (NF, S["epa_rmp"], ""),
 "psm_applicable": ("Y", S["ccs"], "INFERRED"),
 "certifications": ("IARW / GCCA / WFLO member (logos displayed on company site); listed in the 2021 GCCA IARW warehouse member directory; USDA FSIS-listed establishment", S["ccs"]+" ; "+S["gcca"]+" ; https://www.fsis.usda.gov/inspection/fsis-inspected-establishments/claxton-cold-storage (page returned 403 to automated fetch - appeared in search index)", "LIKELY"),
 "est_business_type": ("MIXED", S["ccs"], "LIKELY"),
 "business_type_evidence": "39 refrigerated dock doors against ~230,000 sq ft is a high door-to-footprint ratio (distribution bones, not a pure storage box). Company publishes pallet shuttle service, bulk-movement equipment, export documentation and three dedicated scheduling/export staff, and runs the Royal 4 WISE WMS 3PL system with a customer portal. No case-pick or repack language is published, which keeps it short of full DISTRIBUTION.",
 "services_offered": ("frozen and chill storage; blast freezing; pallet shuttle service; bulk movement; export documentation and scheduling; computerised inventory control with daily customer reports; WISE customer portal", S["ccs"]+" ; "+S["ccs_ct"], "CONFIRMED"),
 "end_markets": ("protein / poultry; export (company cites port access to Savannah, Jacksonville and Charleston)", S["ccs"]+" ; "+S["herald"], "LIKELY"),
 "named_customers_if_public": (NF, "", ""),
 "owner_principal_name": ("William A. 'Billy' Crider Jr. (owner of parent, Crider Foods)", S["herald"], "LIKELY"),
 "owner_title": ("Owner / President, Crider Foods (parent company)", S["herald"], "LIKELY"),
 "owner_source": "Statesboro Herald: 'In addition to the Stillmore plant, Crider owns Claxton Cold Storage in Claxton.' Same article names William A. 'Billy' Crider Jr. as owner and president who started his own company in 1977.",
 "co_owners": (NF, "", ""),
 "officers_from_sos_filing": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "key_ops_manager_name": ("Jim Warren - President / General Manager; Jeff Willoughby - Operations Manager; Vern Letson - Warehouse Manager", S["ccs_ct"], "CONFIRMED"),
 "ownership_type": ("family (subsidiary of family-owned Crider Foods)", S["herald"], "LIKELY"),
 "generation_indicator": ("second", S["herald"], "INFERRED"),
 "main_phone": "(912) 739-9800",
 "main_phone_src": S["ccs"]+" ; "+S["gda"]+" (two independent sources: company website and GA Dept. of Agriculture licence 55172)",
 "main_phone_conf": "CONFIRMED",
 "alt_phones": ("Statesboro facility (912) 386-0653 ; Claxton fax (912) 739-3271 ; Statesboro fax (912) 715-1035", S["ccs"], "CONFIRMED"),
 "owner_direct_phone": NF, "owner_extension": NF,
 "owner_direct_phone_src": "", "owner_direct_phone_conf": "",
 "best_number_to_call": "(912) 739-9800 - Claxton main line. Jim Warren is President/GM and is based at this facility, so he is one transfer from the switchboard; the Statesboro number reaches a satellite site.",
 "gatekeeper_notes": "The company publishes a full staff contact page with named roles: Jessica Fisher, Jaki Schwaderer and Gina Page in scheduling/exports; Jerri Rush in AR/AP; Madison Waters shipping/receiving Claxton; Tamika Brown shipping/receiving Statesboro. Group addresses exports@ and shipping@ exist. CAUTION: several rows on that page pair a person's name with someone else's email address (e.g. 'Jaki Schwaderer' shown against rebekah.grimm@, 'Stephen Allen' against brittany.kenndey@ [sic], 'Tamika Brown' against krista.stevens@) - the page is stale, so confirm who is actually there before using a name. Eastern time. No business hours or 24/7 dispatch published.",
 "owner_email": "jim.warren@claxtoncoldstorage.com  (President/GM, NOT the ultimate owner - no published address found for Billy Crider Jr.)",
 "owner_email_src": S["ccs_ct"], "owner_email_conf": "CONFIRMED",
 "owner_linkedin": (S["jwli"]+" (Jim Warren, President/General Manager)", S["jwli"], "LIKELY"),
 "mailing_address_for_letter": ("Jim Warren, President/General Manager, Claxton Cold Storage, LLC, 6424 Highway 301 South, Claxton, GA 30417", S["ccs"], "CONFIRMED"),
 "best_contact_channel": "Phone. The switchboard is published on two independent sources and the decision-maker sits at that site. Mail is a good second touch because the mailing address is unambiguous. Email exists and is confirmed, but the stale contact page suggests the site is not actively maintained.",
 "succession_signals": ("Parent company owner started the business in 1977 (~49 years); his son runs a SEPARATE company (Coastal Meats, Statesboro) rather than the cold storage; Jim Warren has been President/GM 'since the beginning' per the Royal 4 case study; company website is static .html with dead /about and /contact paths; contact page name/email pairings are visibly stale", S["herald"]+" ; "+S["royal4"]+" ; "+S["ccs_ct"], "LIKELY"),
 "tech_maturity_score": ("4", S["ccs"]+" ; "+S["royal4"], "CONFIRMED"),
 "market_supply_condition": ("Tighter secondary market. SE Georgia (Evans / Bulloch counties) is not among the markets that absorbed heavy speculative cold development; not in a DEPRIORITIZE_METROS market.", S["ccs"], "INFERRED"),
 "nearby_food_production": ("Claxton Poultry Farms (Claxton, same town); Crider Foods (Stillmore, ~25 mi); Vidalia onion production (Toombs/Tattnall, ~25 mi); Port of Savannah ~60 mi", "https://www.claxtonpoultry.com/corporation/ ; "+S["herald"], "LIKELY"),
 "priority_score": 49,
 "score_rationale": "Succession 21/30 (owner ~49 yrs tenure since 1977, next generation went to a different company, dated web presence) + Operational upside 12/25 (already runs WISE WMS and a customer portal, which removes the easiest upside; no case-pick/repack revenue published) + Deal feasibility 8/20 (2 facilities and ~230,000 sq ft almost certainly puts enterprise value above the $5,000,000 ceiling, and the seller is an operating food company rather than a retiring owner) + Market quality 13/15 (poultry belt, 60 mi from Savannah, no oversupply) - Risk 5 (ammonia PSM exposure, apparent poultry-sector customer concentration, stale public-facing data).",
 "disqualifiers": "No hard disqualifier. Soft: estimated enterprise value likely exceeds DEAL_SIZE_CEILING of $5,000,000; ownership sits inside a larger family food business that may not be a willing seller of this unit alone.",
 "research_date": RESEARCH_DATE,
 "sources_consulted": " | ".join([S["ccs"], S["ccs_ct"], S["gda"], S["gcca"], S["rff"], S["herald"], S["royal4"], S["jwli"], S["epa_rmp"], S["sos"]]),
})

# ---------------------------------------------------------------- ESKIMO
targets.append({
 "company_name": ("Eskimo Cold Storage, LLC", S["esk"]+" ; "+S["gda"], "CONFIRMED"),
 "dba_names": (NF, "", ""),
 "website": ("https://www.eskimocold.com", S["esk"], "CONFIRMED"),
 "entity_type": ("LLC", S["gda"]+" (licensed as 'ESKIMO COLD STORAGE, LLC')", "CONFIRMED"),
 "state_of_formation": ("GA", S["gda"], "LIKELY"),
 "year_founded": ("2007 (opened 2 April 2007)", S["esk_story"], "CONFIRMED"),
 "entity_status": ("Active food establishment licence 526653, first issued 2013-07-04, current through 2027-06-30", S["gda"], "CONFIRMED"),
 "loc1_address": ("3001 Athens Highway (US Hwy. 129)", S["esk_ct"]+" ; "+S["gda"], "CONFIRMED"),
 "loc1_city": "Gainesville", "loc1_state": "GA",
 "loc1_county": ("Hall", S["gda"], "CONFIRMED"),
 "loc1_lat_lng": ("34.2817021, -83.7951393", S["nominatim"], "LIKELY"),
 "loc2_address": ("Same site - Building B (second building at 3001 Athens Hwy, USDA warehouse ID V34244B)", S["esk_svc"], "CONFIRMED"),
 "loc2_city": "Gainesville", "loc2_state": "GA",
 "loc2_county": ("Hall", S["gda"], "CONFIRMED"), "loc2_lat_lng": ("34.2817021, -83.7951393", S["nominatim"], "INFERRED"),
 "loc3_address": ("n/a", "", ""), "loc3_city": "", "loc3_state": "",
 "loc3_county": ("", "", ""), "loc3_lat_lng": ("", "", ""),
 "facility_count": ("1 site, 2 buildings (Building A / Building B)", S["esk_svc"], "CONFIRMED"),
 "est_sq_ft": (NF, S["esk"]+" (company publishes pallet positions and dock doors but not square footage)", ""),
 "est_cubic_ft": (NF, "", ""),
 "est_pallet_positions": ("33,600 in Building B alone (2024 expansion); Building A total not published", S["esk_story"], "CONFIRMED"),
 "dock_door_count": ("82 refrigerated dock doors", S["esk_svc"], "CONFIRMED"),
 "rail_served": (NF, "", ""),
 "temp_capability": ("multi-temp (freezer plus convertible temperature rooms for refrigerated / cooler / frozen)", S["esk_svc"], "CONFIRMED"),
 "blast_freeze": ("Y - 24-hour blast freezing cells", S["esk_svc"], "CONFIRMED"),
 "year_built": ("Original facility opened 2007; four convertible storage rooms added spring 2014; Building B added 2024", S["esk_story"], "CONFIRMED"),
 "building_owned_or_leased": (NF, "", ""),
 "refrigerant_type": ("ammonia (computerised ammonia refrigeration system)", S["esk_svc"], "CONFIRMED"),
 "ammonia_charge_lbs": (NF, S["epa_rmp"]+" - EPA RMP Public Data Tool is OFFLINE", ""),
 "rmp_program_level": (NF, S["epa_rmp"], ""), "rmp_last_filed": (NF, S["epa_rmp"], ""),
 "rmp_5yr_accidents": (NF, S["epa_rmp"], ""),
 "psm_applicable": ("Y", S["esk_svc"], "INFERRED"),
 "certifications": ("USDA Mexico-approved export facility; on-site USDA personnel for official grading and inspection; USDA warehouse IDs V34244 (Bldg A) and V34244B (Bldg B); GA Dept. of Agriculture food establishment licence 526653. SQF / BRCGS status NOT FOUND.", S["esk_svc"]+" ; "+S["gda"], "CONFIRMED"),
 "est_business_type": ("MIXED", S["esk_svc"], "LIKELY"),
 "business_type_evidence": "82 refrigerated dock doors is a very high door count and indicates throughput, not a storage box. Published services include case picking, sample shipments, marking and labelling, floor loading and export document preparation - all order-selection work. Against that, the 2024 Building B build-out is deep-storage automation (double-deep pushback plus a Cassioli shuttle system), which is a storage-density investment. Net: mixed, leaning distribution on the dock and storage in Building B.",
 "services_offered": ("blast freezing; export document preparation; marking and labelling; case picking and sample shipments; floor loading; USDA grading; convertible temperature rooms; RF-based real-time inventory; 24/7 customer e-portal", S["esk_svc"], "CONFIRMED"),
 "end_markets": ("poultry and seafood; ice cream; bakery (cakes, pies); fresh/cooler items; export to Mexico", S["esk_story"]+" ; "+S["esk_svc"], "CONFIRMED"),
 "named_customers_if_public": (NF, "", ""),
 "owner_principal_name": ("Steve Williams (President, Founder) and Karen Reece (Vice President, Founder)", S["esk_ct"]+" ; "+S["esk_story"], "CONFIRMED"),
 "owner_title": ("President / Founder ; Vice President / Founder", S["esk_ct"], "CONFIRMED"),
 "owner_source": "Company's own website: /our-story names both as founders, /contact lists both with titles, direct extensions and email addresses.",
 "co_owners": ("David Lathem and Jeff Reedy, described as active partners", S["esk_story"], "CONFIRMED"),
 "officers_from_sos_filing": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "key_ops_manager_name": ("Nick Williams - General Manager; Tim Hicks - Operations Manager; Jill Campbell - Office Manager; Martha Smith - Controller; Mina Ozuna - Human Resources", S["esk_ct"], "CONFIRMED"),
 "ownership_type": ("partnership (two founders plus two active partners)", S["esk_story"], "CONFIRMED"),
 "generation_indicator": ("first (both founders still hold the top two offices). Possible second-generation involvement: the General Manager, Nick Williams, shares a surname with founder Steve Williams - the relationship is NOT published anywhere and must not be assumed.", S["esk_ct"], "INFERRED"),
 "main_phone": "(770) 535-3008",
 "main_phone_src": S["esk_ct"]+" ; "+S["gda"]+" ; "+S["rff"]+" (three independent sources)",
 "main_phone_conf": "CONFIRMED",
 "alt_phones": ("Fax (770) 535-3009. Karen Reece (VP/Founder) mobile (678) 617-6066 - published by the company itself in its own staff directory as a business contact, not an incidentally-surfaced personal number.", S["esk_ct"], "CONFIRMED"),
 "owner_direct_phone": "(770) 535-3008 ext. 230 (Steve Williams, President/Founder)",
 "owner_extension": "230 (Steve Williams); 223 (Karen Reece)",
 "owner_direct_phone_src": S["esk_ct"], "owner_direct_phone_conf": "CONFIRMED",
 "best_number_to_call": "(770) 535-3008 ext. 230 - goes straight to Steve Williams, President and Founder, so there is no gatekeeper at all. If he does not pick up, ext. 223 reaches Karen Reece, the co-founder and the other decision-maker.",
 "gatekeeper_notes": "The company publishes a complete staff directory with direct extensions, so a cold call can bypass the switchboard entirely. Jill Campbell is Office Manager (ext. 222) and Erica Wiley is Senior Office Lead (ext. 221) if a name is needed. A second-shift shipping/receiving lead is listed (Tina Buress, ext. 276), so the site runs at least two shifts. Eastern time. No 24/7 dispatch advertised. The site also has a 'Weather Updates' page, which suggests they post operational notices - worth reading before calling.",
 "owner_email": "swilliams@eskimocold.com (Steve Williams, President/Founder); kreece@eskimocold.com (Karen Reece, VP/Founder)",
 "owner_email_src": S["esk_ct"], "owner_email_conf": "CONFIRMED",
 "owner_linkedin": ("https://www.linkedin.com/company/eskimo-cold-storage-llc (company page). Personal profile for Steve Williams NOT FOUND.", "https://www.linkedin.com/company/eskimo-cold-storage-llc", "LIKELY"),
 "mailing_address_for_letter": ("Steve Williams, President, Eskimo Cold Storage, LLC, 3001 Athens Highway, Gainesville, GA 30507", S["esk_ct"], "CONFIRMED"),
 "best_contact_channel": "Phone, direct dial. A published extension straight to the founder is the single best access this list contains. Email is confirmed and is a reasonable follow-up, but the phone gets a conversation.",
 "succession_signals": ("Steve Williams has a career of more than four decades in public refrigerated warehousing and previously founded Georgia Freezer (three greenfield buildings and six expansions over 11 years) before starting this company in 2007. Karen Reece began in the industry in 1980 at Southeastern Freezer - 46 years. Both founders still hold the top two offices. COUNTER-SIGNAL: the 2024 Building B expansion with a Cassioli shuttle system is a large reinvestment, which usually means the owners are building, not exiting.", S["esk_story"]+" ; "+S["esk_ct"], "CONFIRMED"),
 "tech_maturity_score": ("5", S["esk_svc"], "CONFIRMED"),
 "market_supply_condition": ("Tighter secondary market. Gainesville / Hall County is the centre of the Georgia poultry complex. NOTE: Hall County sits inside the Atlanta-Athens-Gainesville CSA but outside the Atlanta MSA, so no DEPRIORITIZE_METROS deduction was applied - flagged for the user's judgement.", S["gda"], "INFERRED"),
 "nearby_food_production": ("Gainesville is the centre of the north Georgia poultry complex - Fieldale Farms, Mar-Jac Poultry, Koch Foods and Wayne-Sanderson Farms all operate in or near Hall County", S["esk_story"], "LIKELY"),
 "priority_score": 49,
 "score_rationale": "Succession 24/30 (founder with 40+ years in the trade and a prior company behind him, co-founder at 46 years, both still in the top two seats, no published next generation) + Operational upside 8/25 (RF real-time inventory, a 24/7 customer e-portal, blast cells and a 2024 Cassioli shuttle system - this operation is already modern, so there is very little cheap upside to buy) + Deal feasibility 6/20 (33,600 pallet positions in the new building alone, 82 dock doors, and a major 2024 capex programme put enterprise value well above the $5,000,000 ceiling; recent investment also argues against a near-term sale) + Market quality 14/15 (poultry capital, deep customer base, workable labour market) - Risk 3 (ammonia PSM exposure; probable fresh debt from the 2024 expansion).",
 "disqualifiers": "No hard disqualifier. Soft but material: almost certainly above DEAL_SIZE_CEILING of $5,000,000, and the 2024 expansion is evidence of owners in build mode rather than exit mode. Retain for relationship-building rather than as a near-term deal.",
 "research_date": RESEARCH_DATE,
 "sources_consulted": " | ".join([S["esk"], S["esk_story"], S["esk_svc"], S["esk_ct"], S["gda"], S["gcca"], S["rff"], S["epa_rmp"], S["sos"], S["nominatim"]]),
})

# ----------------------------------------------------------- THOMASVILLE
targets.append({
 "company_name": ("Thomasville Cold Storage, LLC", S["gda"]+" ; "+S["tvc"], "CONFIRMED"),
 "dba_names": ("Thomasville Cold (trading name used on the website); 'Thomasville Logistics' reported as a d/b/a", S["tvc"]+" ; https://www.bizapedia.com/ga/thomasville-cold-storage-llc.html (record is paywalled - value taken from the indexed summary, not verified against the filing)", "LIKELY"),
 "website": ("https://thomasvillecold.com", S["tvc"], "CONFIRMED"),
 "entity_type": ("LLC", S["gda"], "CONFIRMED"),
 "state_of_formation": ("GA", S["gda"], "LIKELY"),
 "year_founded": (NF+" (GA Dept. of Agriculture food establishment licence 4789180 first issued 2021-10-25, which is the earliest hard date found)", S["gda"], ""),
 "entity_status": ("Food establishment licence 4789180 current through 2027-06-30", S["gda"], "CONFIRMED"),
 "loc1_address": ("600 Cassidy Road", S["tvc"]+" ; "+S["gda"], "CONFIRMED"),
 "loc1_city": "Thomasville", "loc1_state": "GA",
 "loc1_county": ("Thomas", S["gda"], "CONFIRMED"),
 "loc1_lat_lng": ("30.8591302, -83.9916967", S["nominatim"], "LIKELY"),
 "loc2_address": ("n/a - single facility", "", ""), "loc2_city": "", "loc2_state": "",
 "loc2_county": ("", "", ""), "loc2_lat_lng": ("", "", ""),
 "loc3_address": ("n/a", "", ""), "loc3_city": "", "loc3_state": "",
 "loc3_county": ("", "", ""), "loc3_lat_lng": ("", "", ""),
 "facility_count": ("1", S["tvc"]+" ; "+S["gda"], "CONFIRMED"),
 "est_sq_ft": ("CONFLICT: 75,000 sq ft per the company's own website vs 102,610 rentable sq ft per the LoopNet property record for the same address. Both recorded.", S["tvc"]+" ; "+S["loopnet"], "CONFLICT"),
 "est_cubic_ft": (NF, "", ""),
 "est_pallet_positions": (NF, "", ""),
 "dock_door_count": ("10 dock-high doors plus 2 drive-in / grade-level doors", S["loopnet"], "LIKELY"),
 "rail_served": (NF, "", ""),
 "temp_capability": ("multi-temp - property record lists both Cooler and Freezer space; the company describes itself as a food processing and cold storage facility", S["loopnet"]+" ; "+S["tvc"], "LIKELY"),
 "blast_freeze": (NF, "", ""),
 "year_built": ("1994", S["loopnet"], "LIKELY"),
 "building_owned_or_leased": (NF+" - the property was previously marketed for SALE (not lease) via Binswanger, which implies fee ownership by the occupier or a related party", S["loopnet"], ""),
 "refrigerant_type": (NF, "", ""),
 "ammonia_charge_lbs": (NF, S["epa_rmp"]+" - EPA RMP Public Data Tool is OFFLINE", ""),
 "rmp_program_level": (NF, S["epa_rmp"], ""), "rmp_last_filed": (NF, S["epa_rmp"], ""),
 "rmp_5yr_accidents": (NF, S["epa_rmp"], ""),
 "psm_applicable": (NF+" - cannot be determined; refrigerant type is unpublished", "", ""),
 "certifications": (NF+" (only the GA Dept. of Agriculture food establishment licence was found; no SQF, BRCGS, USDA or customs-bonded evidence)", S["gda"], ""),
 "est_business_type": ("STORAGE", S["tvc"]+" ; "+S["loopnet"], "INFERRED"),
 "business_type_evidence": "10 dock-high doors against roughly 75,000-102,610 sq ft is a low door-to-footprint ratio - about one door per 8,000-10,000 sq ft, versus one per 5,900 sq ft at Claxton. The website is a single page with no mention of case picking, repack, kitting, co-packing, labelling, e-commerce fulfilment, EDI or a WMS, and lists no shifts. 32-foot clear height on the property record is a storage-density spec. Everything points to a storage box in a building that has the acreage (13.13) and clear height to support more.",
 "services_offered": ("'food processing and cold storage' - the website gives no service list beyond that phrase", S["tvc"], "CONFIRMED"),
 "end_markets": (NF, "", ""),
 "named_customers_if_public": (NF, "", ""),
 "owner_principal_name": ("Ming Shin Kou, reported as manager/member", "https://www.bizapedia.com/ga/thomasville-cold-storage-llc.html (paywalled; taken from the search-engine summary of that record, NOT verified against the underlying GA SOS filing)", "INFERRED"),
 "owner_title": ("Manager / Member", "as above", "INFERRED"),
 "owner_source": "Search-engine summary of a Bizapedia record. Bizapedia itself is behind a $199/yr paywall and was not accessed; ecorp.sos.ga.gov is behind a Cloudflare interstitial. This name MUST be confirmed manually before it is used in any outreach - see Manual_Followups.",
 "co_owners": (NF, "", ""),
 "officers_from_sos_filing": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "key_ops_manager_name": ("John Miller - contact of record on the GA Dept. of Agriculture food establishment licence", S["gda"], "CONFIRMED"),
 "ownership_type": (NF, "", ""),
 "generation_indicator": ("unknown", "", ""),
 "main_phone": "(229) 226-3015",
 "main_phone_src": S["tvc"]+" ; "+S["gda"]+" (two independent sources: company website and GA Dept. of Agriculture licence 4789180)",
 "main_phone_conf": "CONFIRMED",
 "alt_phones": (NF, "", ""),
 "owner_direct_phone": NF, "owner_extension": NF,
 "owner_direct_phone_src": "", "owner_direct_phone_conf": "",
 "best_number_to_call": "(229) 226-3015 - the only published number, and it is the office line at a single-site company, so whoever answers is within a few feet of the decision-maker. Ask for John Miller by name; he is the person the state licence names.",
 "gatekeeper_notes": "Website publishes office hours as 07:00-17:00 (Eastern) and invites visitors to 'give us a call or message to schedule an appointment' - a small front office rather than a staffed reception. There is no named receptionist, no staff directory, no 24/7 dispatch and no email address anywhere on the site; the only web contact is a reCAPTCHA-protected form. John Miller is the only individual name attached to the business in any public record found.",
 "owner_email": NF+" - no email address is published anywhere on the company website or in the state licence record",
 "owner_email_src": S["tvc"]+" ; "+S["gda"], "owner_email_conf": "",
 "owner_linkedin": (NF, "", ""),
 "mailing_address_for_letter": ("John Miller, Thomasville Cold Storage, LLC, 600 Cassidy Road, Thomasville, GA 31792", S["gda"]+" ; "+S["tvc"], "CONFIRMED"),
 "best_contact_channel": "Phone first, mail second. There is no email and no LinkedIn presence, so those channels do not exist. A letter to the street address is unusually likely to reach the principal at a business this small, and the absence of any digital front door means a letter will stand out.",
 "succession_signals": ("The property at 600 Cassidy Road was marketed FOR SALE through Binswanger on LoopNet (the listing is now inactive, so it either sold, was withdrawn, or expired). Single-page brochure website with a contact form and nothing else. No WMS, no customer portal, no EDI, no e-commerce language. No job postings found. No named leadership published. Building dates from 1994. Every one of these is a low-engagement signal.", S["loopnet"]+" ; "+S["tvc"], "LIKELY"),
 "tech_maturity_score": ("1", S["tvc"], "CONFIRMED"),
 "market_supply_condition": ("Tighter secondary market. Thomas County in SW Georgia is well outside the metros that absorbed speculative cold development, and is not a DEPRIORITIZE_METROS market.", "", "INFERRED"),
 "nearby_food_production": ("Thomasville is the headquarters town of Flowers Foods; SW Georgia pecan, vegetable and produce belt; Cairo and Bainbridge processing corridor within ~30 mi; Tallahassee FL market ~35 mi", "", "INFERRED"),
 "priority_score": 64,
 "score_rationale": "Succession 18/30 (property previously listed for sale, one-page brochure site, no leadership published, no hiring activity found, 1994 building - but no owner-tenure evidence exists either way, which caps the score) + Operational upside 22/25 (no WMS, no portal, no EDI, no value-added service list at all, in a 13-acre site with 32-foot clear height - the building has more capability than the business is currently selling) + Deal feasibility 17/20 (single facility, 75,000-102,610 sq ft, plausibly inside the $5,000,000 ceiling, apparently owner-occupied real estate, not currently marketed) + Market quality 13/15 (SW Georgia ag belt, Flowers Foods in town, no oversupply) - Risk 6 (10 dock doors against ~100,000 sq ft is genuinely low throughput capacity; refrigeration age and refrigerant unknown on a 1994 building; ownership is opaque pending a Secretary of State check).",
 "disqualifiers": "None identified. Two open risks before this becomes actionable: the ownership name is unverified, and the square-footage conflict (75,000 vs 102,610) needs resolving.",
 "research_date": RESEARCH_DATE,
 "sources_consulted": " | ".join([S["tvc"], S["loopnet"], S["gda"], S["nominatim"], S["epa_rmp"], S["sos"], "https://www.bizapedia.com/ga/thomasville-cold-storage-llc.html"]),
})

# ------------------------------------------------------- DRY & COLD STG
targets.append({
 "company_name": ("Dry & Cold Storage, Inc.", S["gda"]+" (licensee of record, licence 6317135)", "CONFIRMED"),
 "dba_names": ("Cold Storage Atlanta", S["csa"]+" ; "+S["gda"]+" - the website and the state licence publish the same telephone number, (770) 415-5200", "LIKELY"),
 "website": ("https://coldstorageatlanta.com", S["csa"], "LIKELY"),
 "entity_type": ("Corporation (Inc.)", S["gda"], "CONFIRMED"),
 "state_of_formation": ("GA", S["gda"], "LIKELY"),
 "year_founded": (NF+" (GA food establishment licence 6317135 first issued 2026-04-30 - a recent licence, which may mean a new entity or a re-registration)", S["gda"], ""),
 "entity_status": ("Food establishment licence 6317135 current through 2027-06-30", S["gda"], "CONFIRMED"),
 "loc1_address": ("CONFLICT: 126 Forest Parkway per the GA Dept. of Agriculture licence, vs 16 Forest Parkway Building A per business-directory listings for the 'Cold Storage Atlanta' trading name. Both recorded.", S["gda"]+" ; https://us.centralindex.com/company/adb4c08643de7470a212e70cba1e5a84/cold-storage-atlanta/forest-park", "CONFLICT"),
 "loc1_city": "Forest Park", "loc1_state": "GA",
 "loc1_county": ("Clayton", S["gda"], "CONFIRMED"),
 "loc1_lat_lng": ("33.6184089, -84.3909903 (for 126 Forest Parkway)", S["nominatim"], "LIKELY"),
 "loc2_address": ("n/a - single facility", "", ""), "loc2_city": "", "loc2_state": "",
 "loc2_county": ("", "", ""), "loc2_lat_lng": ("", "", ""),
 "loc3_address": ("n/a", "", ""), "loc3_city": "", "loc3_state": "",
 "loc3_county": ("", "", ""), "loc3_lat_lng": ("", "", ""),
 "facility_count": ("1", S["gda"]+" ; "+S["csa"], "LIKELY"),
 "est_sq_ft": (NF+" - not published. 2,600 pallet positions implies very roughly 25,000-35,000 sq ft of racked temperature-controlled space at typical single/double-deep densities, which would sit just above MIN_FACILITY_SIZE, but this is arithmetic on a published pallet count and NOT a measured figure.", S["csa"], "INFERRED"),
 "est_cubic_ft": (NF, "", ""),
 "est_pallet_positions": ("2,600 standard pallet positions (refrigeration and freezer)", S["csa"], "CONFIRMED"),
 "dock_door_count": (NF, "", ""),
 "rail_served": (NF, "", ""),
 "temp_capability": ("multi-temp plus ambient - refrigeration, freezer and dry/ambient rack and bulk storage all advertised", S["csa"], "CONFIRMED"),
 "blast_freeze": ("Y", S["csa"], "CONFIRMED"),
 "year_built": (NF+" - the company describes the building as a 'former meat processing facility'", S["csa"], ""),
 "building_owned_or_leased": (NF, "", ""),
 "refrigerant_type": (NF, "", ""),
 "ammonia_charge_lbs": (NF, S["epa_rmp"]+" - EPA RMP Public Data Tool is OFFLINE", ""),
 "rmp_program_level": (NF, S["epa_rmp"], ""), "rmp_last_filed": (NF, S["epa_rmp"], ""),
 "rmp_5yr_accidents": (NF, S["epa_rmp"], ""),
 "psm_applicable": (NF+" - refrigerant unknown; at ~2,600 pallet positions a packaged HFC system is at least as likely as ammonia, so PSM may well not apply", "", ""),
 "certifications": ("Advertises itself as a 'USDA food grade warehouse'; holds GA Dept. of Agriculture food establishment licence 6317135. No SQF, BRCGS or customs-bonded evidence found.", S["csa"]+" ; "+S["gda"], "LIKELY"),
 "est_business_type": ("DISTRIBUTION", S["csa"], "CONFIRMED"),
 "business_type_evidence": "The published service list is almost entirely order-selection and handling work rather than storage: palletizing, case picking, pick orders and pallet build, container unloading and reloading, repacking, cross-docking, restacking, kitting, sorting, load rework, tempering, load shift and pallet wrapping, plus order fulfilment. The company also runs its own refrigerated box trucks and reefer trailers and markets a mobile cold storage trailer. Storage is sold in 24-hour increments ('24 hours or 24 months'). This is a handling business, not a rent-the-cube business.",
 "services_offered": ("cold and dry storage; blast freezing; cross-docking; order fulfilment; 3PL; distressed-load recovery; refrigerated transport (own box trucks and reefer trailers); mobile cold storage trailer; container unload/reload; repacking, kitting, sorting, restacking, tempering, load rework", S["csa"], "CONFIRMED"),
 "end_markets": ("foodservice and retail distressed-freight recovery; general frozen and chilled food handling", S["csa"], "LIKELY"),
 "named_customers_if_public": (NF, "", ""),
 "owner_principal_name": ("Latron Price - named as the contact of record on the GA Dept. of Agriculture licence. NOTE: this is the licence contact, which is not the same thing as an ownership record; a person of the same name is publicly associated with other Atlanta food businesses, so identity must be confirmed before use.", S["gda"], "LIKELY"),
 "owner_title": (NF+" - the licence records a contact, not a title", S["gda"], ""),
 "owner_source": "GA Dept. of Agriculture food establishment licence 6317135, contact field.",
 "co_owners": (NF, "", ""),
 "officers_from_sos_filing": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "key_ops_manager_name": (NF+" - the website publishes no individual names", S["csa"], ""),
 "ownership_type": (NF, "", ""),
 "generation_indicator": ("unknown", "", ""),
 "main_phone": "(770) 415-5200",
 "main_phone_src": S["csa"]+" ; "+S["gda"]+" (two independent sources: the trading website's 24/7 line and the GA Dept. of Agriculture licence record)",
 "main_phone_conf": "CONFIRMED",
 "alt_phones": (NF, "", ""),
 "owner_direct_phone": NF, "owner_extension": NF,
 "owner_direct_phone_src": "", "owner_direct_phone_conf": "",
 "best_number_to_call": "(770) 415-5200 - the site advertises this as a 24/7 line answered for immediate appointments, so it is very likely to be picked up by someone with authority rather than a switchboard. Calling outside normal business hours may actually reach a principal faster.",
 "gatekeeper_notes": "The website advertises 24/7 availability and 'immediate appointments', and states the company takes Comchek, EFS checks and government purchase cards - this is a business geared to answering the phone from drivers and brokers at any hour. No named staff, no reception, no business hours published. Eastern time. Because it sells distressed-load recovery, an inbound call is treated as a live opportunity, so expect to be qualified quickly.",
 "owner_email": NF+" - no email address published on the website; the site directs all contact to the telephone number",
 "owner_email_src": S["csa"], "owner_email_conf": "",
 "owner_linkedin": (NF, "", ""),
 "mailing_address_for_letter": ("Dry & Cold Storage, Inc., 126 Forest Parkway, Forest Park, GA 30297 (address per the state licence; confirm against the 16 Forest Parkway listings before mailing)", S["gda"], "LIKELY"),
 "best_contact_channel": "Phone. It is a 24/7 answered line at a company that sells urgency, there is no published email, and there is no LinkedIn presence. Mail is a weak second because the street address is in conflict between two sources.",
 "succession_signals": ("Dated brochure website with no portal, no EDI, no WMS and no online booking. No named leadership anywhere. Operating out of a repurposed former meat processing plant. State licence issued only in April 2026, so either a new entity or a recent re-registration - this cuts both ways and needs the Secretary of State record to interpret.", S["csa"]+" ; "+S["gda"], "LIKELY"),
 "tech_maturity_score": ("2", S["csa"], "CONFIRMED"),
 "market_supply_condition": ("Atlanta metro (Forest Park, Clayton County). This is a DEPRIORITIZE_METROS market and a market-quality deduction has been applied for that reason. Atlanta absorbed heavy speculative cold-storage development in the last building cycle, including the Arcadia Cold, Vertical Cold and Agile Cold greenfield facilities identified during this search.", S["gda"], "INFERRED"),
 "nearby_food_production": ("Atlanta State Farmers Market is immediately adjacent at Forest Park; Hartsfield-Jackson air cargo ~4 mi; I-75/I-85/I-285 interchange access; dense metro foodservice distribution base", S["csa"], "LIKELY"),
 "priority_score": 40,
 "score_rationale": "Succession 10/30 (dated web presence and no digital tooling, but the recent 2026 licence and the total absence of owner-tenure evidence mean there is no real succession case yet) + Operational upside 18/25 (already sells a deep value-added handling list, which is the hard part; what is missing is any systems layer - no WMS, no portal, no EDI - and that is buyable) + Deal feasibility 16/20 (single small facility, very likely inside the $5,000,000 ceiling, independent, not marketed) + Market quality 6/15 (Atlanta metro, explicitly deprioritised for speculative-supply overhang; offset partly by the Farmers Market and airport adjacency) - Risk 10 (facility may fall below the 20,000 sq ft floor; the entity-to-trading-name link is inferred from a shared telephone number rather than a filing; the street address conflicts between sources; three similarly-named Forest Park cold storage websites make identity genuinely muddy).",
 "disqualifiers": "Not disqualified, but two things must be settled before spending time: (1) whether the facility clears MIN_FACILITY_SIZE of 20,000 sq ft, and (2) whether Dry & Cold Storage, Inc. is in fact the operator behind coldstorageatlanta.com. Both are answerable with one phone call and one Secretary of State search.",
 "research_date": RESEARCH_DATE,
 "sources_consulted": " | ".join([S["csa"], S["gda"], S["nominatim"], S["epa_rmp"], S["sos"], "https://us.centralindex.com/company/adb4c08643de7470a212e70cba1e5a84/cold-storage-atlanta/forest-park"]),
})

# ------------------------------------------------------------ HIEMAL
targets.append({
 "company_name": ("Hiemal Cold Storage (trading as 'Hiemal Cold')", S["gda"]+" ; "+S["hie"], "CONFIRMED"),
 "dba_names": ("Hiemal Cold", S["hie"], "CONFIRMED"),
 "website": ("https://hiemalcold.com", S["hie"], "CONFIRMED"),
 "entity_type": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "state_of_formation": ("GA", S["gda"], "LIKELY"),
 "year_founded": (NF+" (GA food establishment licence 5510629 first issued 2024-08-15 - earliest hard date found)", S["gda"], ""),
 "entity_status": ("Food establishment licence 5510629 current through 2027-06-30", S["gda"], "CONFIRMED"),
 "loc1_address": ("345 3rd Street", S["gda"], "CONFIRMED"),
 "loc1_city": "Forest Park", "loc1_state": "GA",
 "loc1_county": ("Clayton", S["gda"], "CONFIRMED"),
 "loc1_lat_lng": ("33.6130830, -84.3790149", S["nominatim"], "LIKELY"),
 "loc2_address": ("n/a - single facility", "", ""), "loc2_city": "", "loc2_state": "",
 "loc2_county": ("", "", ""), "loc2_lat_lng": ("", "", ""),
 "loc3_address": ("n/a", "", ""), "loc3_city": "", "loc3_state": "",
 "loc3_county": ("", "", ""), "loc3_lat_lng": ("", "", ""),
 "facility_count": ("1", S["gda"], "LIKELY"),
 "est_sq_ft": (NF+" - not published anywhere; the website carries no address, no capacity and no facility specification at all", S["hie"], ""),
 "est_cubic_ft": (NF, "", ""), "est_pallet_positions": (NF, "", ""),
 "dock_door_count": (NF, "", ""),
 "rail_served": ("N (currently) - the website lists 'Rail Service' as Coming Soon", S["hie"], "CONFIRMED"),
 "temp_capability": ("multi-temp plus ambient - 'short and long-term dry and cold storage'", S["hie"], "CONFIRMED"),
 "blast_freeze": ("N (currently) - the website lists 'Blast Freezing' as Coming Soon", S["hie"], "CONFIRMED"),
 "year_built": (NF, "", ""), "building_owned_or_leased": (NF, "", ""),
 "refrigerant_type": (NF, "", ""),
 "ammonia_charge_lbs": (NF, S["epa_rmp"]+" - EPA RMP Public Data Tool is OFFLINE", ""),
 "rmp_program_level": (NF, S["epa_rmp"], ""), "rmp_last_filed": (NF, S["epa_rmp"], ""),
 "rmp_5yr_accidents": (NF, S["epa_rmp"], ""),
 "psm_applicable": (NF, "", ""),
 "certifications": ("GA Dept. of Agriculture food establishment licence 5510629. No SQF, BRCGS, USDA or customs-bonded evidence found.", S["gda"], "CONFIRMED"),
 "est_business_type": ("MIXED", S["hie"], "INFERRED"),
 "business_type_evidence": "The published service list mixes storage with handling and freight: cross-dock, tempering, packaging, labelling, import and export service, and a logistics arm running its own fleet plus local carrier relationships for full-load and LTL. Two of the storage-side capabilities that would mark a serious PRW - blast freezing and rail - are advertised as Coming Soon, which is the tell that this is an early-stage operation still assembling capability rather than an established storage box.",
 "services_offered": ("short and long-term dry and cold storage; cross dock; tempering; packaging; labelling; import service; export service; logistics with own fleet plus local carriers, full-load and LTL across the contiguous US. Blast freezing and rail service advertised as Coming Soon.", S["hie"], "CONFIRMED"),
 "end_markets": ("retailers and food service providers", S["hie"], "CONFIRMED"),
 "named_customers_if_public": (NF, "", ""),
 "owner_principal_name": ("Tarrence Houston - contact of record on the GA Dept. of Agriculture licence. This is a licence contact field, not an ownership record.", S["gda"], "LIKELY"),
 "owner_title": (NF, S["gda"], ""),
 "owner_source": "GA Dept. of Agriculture food establishment licence 5510629, contact field. No corroborating source found; the company website publishes no individual names.",
 "co_owners": (NF, "", ""),
 "officers_from_sos_filing": (NF, S["sos"]+" (blocked - see Manual_Followups)", ""),
 "key_ops_manager_name": (NF, S["hie"], ""),
 "ownership_type": (NF, "", ""), "generation_indicator": ("unknown", "", ""),
 "main_phone": "(404) 282-2967",
 "main_phone_src": S["gda"]+" (GA Dept. of Agriculture food establishment licence 5510629). SINGLE SOURCE - the company website carries no telephone number, only a 'Contact Us' form, so this could not be cross-checked.",
 "main_phone_conf": "CONFIRMED",
 "alt_phones": (NF, "", ""),
 "owner_direct_phone": NF, "owner_extension": NF,
 "owner_direct_phone_src": "", "owner_direct_phone_conf": "",
 "best_number_to_call": "(404) 282-2967 - the only number found, and it comes from a government business filing rather than a directory, so it is the number the business itself gave the state. Ask for Tarrence Houston, the contact named on that same filing.",
 "gatekeeper_notes": "Nothing published to navigate with: no staff names on the website, no business hours, no reception, no dispatch line, no address on the site (the address comes from the state licence, not the company). Eastern time. Because the number comes only from a licence filing and not from the company's own published material, treat it as a main line that may ring into a small office or straight to a principal. The site's only contact route is a 'Get A Quote' form.",
 "owner_email": NF+" - no email address published on the website or in the licence record",
 "owner_email_src": S["hie"]+" ; "+S["gda"], "owner_email_conf": "",
 "owner_linkedin": (NF, "", ""),
 "mailing_address_for_letter": ("Tarrence Houston, Hiemal Cold Storage, 345 3rd Street, Forest Park, GA 30297", S["gda"], "CONFIRMED"),
 "best_contact_channel": "Phone. It is the only channel that exists - there is no published email, no LinkedIn and no address on the company's own site. Mail would work as a follow-up using the licence address.",
 "succession_signals": ("Weak-to-none, and in the opposite direction: this reads as a young business building capability, not an owner winding down. Licence first issued August 2024. Two core capabilities advertised as Coming Soon. Thin website with a misspelling of the company's own name in body copy ('Heimal'). No WMS, no portal, no EDI. There is no owner-tenure evidence of any kind in the public record.", S["hie"]+" ; "+S["gda"], "LIKELY"),
 "tech_maturity_score": ("2", S["hie"], "CONFIRMED"),
 "market_supply_condition": ("Atlanta metro (Forest Park, Clayton County). DEPRIORITIZE_METROS deduction applied - Atlanta took heavy speculative cold development in the last cycle.", S["gda"], "INFERRED"),
 "nearby_food_production": ("Atlanta State Farmers Market at Forest Park; Hartsfield-Jackson air cargo ~4 mi; metro Atlanta foodservice distribution base", "", "INFERRED"),
 "priority_score": 28,
 "score_rationale": "Succession 4/30 (a 2024 licence and Coming Soon capabilities point to a business being built, not handed on; no owner-tenure evidence exists) + Operational upside 15/25 (genuinely low tech maturity and an incomplete service set, so there is headroom - but buying headroom at a business with no established book is speculation rather than upside) + Deal feasibility 15/20 (single facility, small, independent, almost certainly inside the $5,000,000 ceiling, not marketed) + Market quality 6/15 (Atlanta metro, deprioritised) - Risk 12 (facility size is entirely unpublished and may well fall below the 20,000 sq ft floor; the public record is extremely thin; the phone number rests on a single source; no financial, capacity or customer evidence of any kind).",
 "disqualifiers": "Not formally disqualified, but the lowest-conviction row on this sheet. It is included because it is a genuine, independent, single-site Georgia cold storage operator that the screen surfaced - not because the evidence supports pursuing it yet. Verify facility size against MIN_FACILITY_SIZE before spending any further time.",
 "research_date": RESEARCH_DATE,
 "sources_consulted": " | ".join([S["hie"], S["gda"], S["nominatim"], S["epa_rmp"], S["sos"]]),
})

# =======================================================================
# Workbook assembly
# =======================================================================
FONT = "Arial"
wb = Workbook(); wb.remove(wb.active)

HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
SRC_FILL = PatternFill("solid", fgColor="D9E2F3")
CONF_FILL = PatternFill("solid", fgColor="E2EFDA")
BODY = Font(name=FONT, size=10)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

def finish(ws, ncols, nrows, freeze="A2", widths=None, wrap_from=1):
    ws.freeze_panes = freeze
    ws.auto_filter.ref = "A1:%s%d" % (get_column_letter(ncols), max(nrows, 1))
    for c in range(1, ncols+1):
        cell = ws.cell(row=1, column=c)
        cell.fill = HDR_FILL; cell.font = HDR_FONT
        cell.alignment = Alignment(vertical="center", wrap_text=True)
        h = str(cell.value or "")
        if h.endswith("_src"): 
            for r in range(2, nrows+1): ws.cell(row=r, column=c).fill = SRC_FILL
        if h.endswith("_conf"):
            for r in range(2, nrows+1): ws.cell(row=r, column=c).fill = CONF_FILL
        # autofit (capped)
        longest = len(h)
        for r in range(2, nrows+1):
            v = ws.cell(row=r, column=c).value
            if v is not None: longest = max(longest, min(len(str(v)), 120))
        ws.column_dimensions[get_column_letter(c)].width = min(max(longest+2, 10), 55)
    ws.row_dimensions[1].height = 34
    for r in range(2, nrows+1):
        for c in range(1, ncols+1):
            cl = ws.cell(row=r, column=c)
            cl.font = BODY; cl.border = BORDER
            cl.alignment = Alignment(vertical="top", wrap_text=True)

# ---- Targets ----
ws = wb.create_sheet("Targets")
headers = []
for name, prov in FIELDS:
    headers.append(name)
    if prov: headers += [name+"_src", name+"_conf"]
ws.append(headers)
for t in targets: ws.append(row(t))

# colour-code priority_score
pcol = headers.index("priority_score")+1
GREEN = PatternFill("solid", fgColor="C6EFCE"); YELLOW = PatternFill("solid", fgColor="FFEB9C"); GRAY = PatternFill("solid", fgColor="D9D9D9")
finish(ws, len(headers), len(targets)+1)
for r in range(2, len(targets)+2):
    v = ws.cell(row=r, column=pcol).value
    ws.cell(row=r, column=pcol).fill = GREEN if v >= 70 else (YELLOW if v >= 40 else GRAY)
    ws.cell(row=r, column=pcol).font = Font(name=FONT, size=10, bold=True)
ws.column_dimensions[get_column_letter(pcol)].width = 14

json.dump({"headers": headers, "rows": len(targets)}, open("_targets_meta.json","w"))
print("Targets tab: %d columns x %d rows" % (len(headers), len(targets)))
wb.save(OUT)
