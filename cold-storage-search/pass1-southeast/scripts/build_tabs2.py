# -*- coding: utf-8 -*-
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

RESEARCH_DATE="2026-08-18"; OUT="cold-storage-targets-%s.xlsx"%RESEARCH_DATE
wb=load_workbook(OUT)
FONT="Arial"
HDR_FILL=PatternFill("solid",fgColor="1F3864"); HDR_FONT=Font(name=FONT,bold=True,color="FFFFFF",size=10)
BODY=Font(name=FONT,size=10); THIN=Side(style="thin",color="BFBFBF")
BORDER=Border(left=THIN,right=THIN,top=THIN,bottom=THIN)

def finish(ws,ncols,nrows):
    ws.freeze_panes="A2"; ws.auto_filter.ref="A1:%s%d"%(get_column_letter(ncols),max(nrows,1))
    for c in range(1,ncols+1):
        cell=ws.cell(row=1,column=c); cell.fill=HDR_FILL; cell.font=HDR_FONT
        cell.alignment=Alignment(vertical="center",wrap_text=True)
        longest=len(str(cell.value or ""))
        for r in range(2,nrows+1):
            v=ws.cell(row=r,column=c).value
            if v is not None: longest=max(longest,min(len(str(v)),140))
        ws.column_dimensions[get_column_letter(c)].width=min(max(longest+2,12),62)
    ws.row_dimensions[1].height=32
    for r in range(2,nrows+1):
        for c in range(1,ncols+1):
            cl=ws.cell(row=r,column=c); cl.font=BODY; cl.border=BORDER
            cl.alignment=Alignment(vertical="top",wrap_text=True)

# ==================== TAB 2: Outreach_Briefs ====================
ws=wb.create_sheet("Outreach_Briefs")
cols=["company_name","three_specific_facts","likely_pain_points","suggested_angle","phone_opener","things_to_avoid","open_questions"]
ws.append(cols)
briefs=[
[
"Claxton Cold Storage, LLC",
"1) Runs an ammonia system across roughly 2,000,000 cubic feet at the Claxton building, with 100,000 sq ft held at -10F. 2) Carries 22 refrigerated dock doors at Claxton and 17 at Statesboro - 39 across ~230,000 sq ft, which is a distribution door ratio, not a storage box. 3) Runs the Royal 4 WISE WMS with a customer-facing portal, and staffs three named people purely on scheduling and export documentation.",
"Ammonia at that volume puts them squarely in PSM and RMP scope, which is a compliance and insurance load a two-site independent carries alone. The public contact page pairs several staff names with other people's email addresses, so customer-facing data has not been maintained - a symptom of a thin back office. Customer mix looks concentrated in poultry (parent Crider Foods, Claxton Poultry in the same town), which is a single-commodity exposure. And they compete for the same Savannah export freight as Americold, Lineage and the new Vertical Cold and MEDLOG builds in Pooler and Rincon.",
"Come in on the export side: they have built real export-documentation capability for a two-site operator, and that is the piece a buyer would pay for - ask what it would take for that capability to serve more than the poultry belt.",
"Hi, I'm trying to reach Jim Warren. My name is [X] - I'm not a broker, I'm buying one cold storage business to run myself. I've been looking at the Savannah export corridor, and Claxton is one of the only independents I've found that staffs export documentation properly instead of pushing it back on the customer. I wanted about five minutes with him, whenever suits - is he around?",
"Do not call it a small operation - 2,000,000 cubic feet and 39 dock doors is a serious asset and they know it. Do not assume Jim Warren is the owner; the business sits under Crider Foods and Billy Crider Jr. is the principal. Do not lead with succession or retirement - the ownership is an operating food company, not a retiring founder, and that framing will land wrong. Do not reference the stale contact page.",
"Who actually makes a sale decision - Crider Foods or the cold storage entity? Is the Statesboro building owned or leased? What share of throughput is Crider/Claxton Poultry versus third-party customers? What is the actual ammonia charge and when was the last RMP filed? Has the refrigeration plant been recapitalised, and when?"
],
[
"Eskimo Cold Storage, LLC",
"1) Opened 2 April 2007, and Steve Williams had already founded Georgia Freezer before that - three greenfield buildings and six expansions over eleven years. 2) The 2024 Building B expansion added 33,600 pallet positions on double-deep pushback with a Cassioli shuttle system. 3) Refrigerated dock with 82 doors, 24-hour blast cells, computerised ammonia plant, and USDA personnel on site for official grading - plus Mexico export approval.",
"Very little, honestly - and that is the finding. This is the most operationally mature independent in Georgia. The real pressures are the debt service on a 2024 automation build, ammonia PSM/RMP compliance carried by a single-site operator, and the fact that both founders are 40+ years into their careers with no published successor. Nick Williams is General Manager and shares the founder's surname, but the relationship is not published anywhere and should not be assumed.",
"Do not pitch a purchase. Open as a peer who wants to understand how a single-site independent justified a Cassioli shuttle investment - and let a relationship exist for when the founders' timeline changes.",
"Hi Steve, my name is [X]. I'm buying and running one cold storage business, and I'm working my way through the Southeast learning who did what. You put a Cassioli shuttle into Building B in 2024 - that's an unusual call for a single-site independent and I'd genuinely like to understand how you underwrote it. Have you got ten minutes some time this week?",
"Do not treat this as a distressed or sleepy asset - it is the opposite, and suggesting otherwise will end the call. Do not ask about age or retirement. Do not speculate about whether Nick Williams is family; it is not published. Do not confuse this with Georgia Freezer, which was Steve Williams's earlier and separate company. Do not use Karen Reece's published mobile for a first cold call - use the extension.",
"What is the total square footage and pallet count across both buildings? Is the real estate owned? How was the 2024 expansion financed and what does the amortisation look like? What is the ownership split between the two founders and partners David Lathem and Jeff Reedy? Is there any agreed succession or buy-sell arrangement? What is the actual ammonia charge?"
],
[
"Thomasville Cold Storage, LLC",
"1) The building at 600 Cassidy Road dates from 1994, sits on 13.13 acres with 32-foot clear height, and has 10 dock-high doors plus 2 drive-in. 2) The property was marketed for sale through Binswanger; that listing is now inactive. 3) There is a real square-footage discrepancy in the public record - the company's own site says 75,000 sq ft, the property record says 102,610 rentable.",
"Ten dock doors against roughly 100,000 sq ft is about one door per 8,000-10,000 sq ft - roughly half the door density Claxton runs. That caps throughput and pushes the revenue mix toward rent-the-cube storage, which is the lowest-margin thing a cold building can do. There is no WMS, no customer portal, no EDI and no published service list, so customers get no visibility. And the July 2028 FSMA 204 traceability deadline is going to be difficult for a facility with no inventory system at all. A 1994 refrigeration plant is also at the age where major components come due.",
"Ask directly about the Binswanger listing - whether it sold, was withdrawn, or simply expired - and whether the owner would consider a direct sale to an operator rather than going back to market.",
"Hi, I'm hoping to catch John Miller. My name is [X] - I'm buying one cold storage business to run myself, not a broker. I saw the building on Cassidy Road was listed with Binswanger a while back and I couldn't tell whether that ever went anywhere. If it's still owned by the same people I'd really like to talk to whoever makes that call. Is John in today?",
"Do not assume Ming Shin Kou is the owner - that name comes from a paywalled aggregator summary and has not been confirmed against the Secretary of State filing. Do not quote either square footage as fact; ask which is right. Do not open with a lowball framing just because the site is a one-page brochure - a 13-acre site with 32-foot clear in the SW Georgia ag belt has real value. Do not assume the listing means distress; it may simply have expired.",
"Who actually owns the entity and the real estate? Did the Binswanger listing produce an offer, and at what number? What refrigerant, and when was the plant last rebuilt? Is the 75,000 vs 102,610 gap freezer-only versus total under roof? Who are the customers and how is revenue split between storage and handling? Is anything USDA or SQF certified?"
],
[
"Dry & Cold Storage, Inc. (d/b/a Cold Storage Atlanta)",
"1) 2,600 standard pallet positions across refrigeration and freezer, operating out of what the company itself calls a former meat processing facility. 2) Sells storage in 24-hour increments and runs its own refrigerated box trucks and reefer trailers, plus a mobile cold storage trailer. 3) Takes Comchek, EFS checks and government purchase cards - it is set up to transact with drivers at the dock, at any hour.",
"The whole model is built on urgency and distressed loads, which is high-margin but volatile and relationship-dependent rather than contracted. There is no WMS, no customer portal and no EDI, so nothing is systematised and it is hard to see how the business would survive the owner walking out. FSMA 204 traceability in July 2028 is a real problem for a business with no inventory system. Atlanta also took heavy speculative cold development in the last cycle, so the contracted-storage end of the market is competitive.",
"Come in on the distressed-load niche specifically - it is a genuinely defensible position that the big operators will not serve, and ask how much of it is contracted versus opportunistic.",
"Hi - I'm calling about the cold storage on Forest Parkway. My name is [X]; I'm buying one cold storage business to operate myself. What caught my attention is that you'll take a distressed reefer load at two in the morning and take a Comchek for it - none of the big operators will touch that. I'd like to understand how much of your volume works that way. Have you got a few minutes, or is there a better time to call?",
"Do not confuse this with the other similarly named Forest Park operators - Atlanta Best Cold Storage and the atlantacoldstorage.org site are separate web presences, and one of the three may be a lead-generation site rather than an operator. Confirm you are talking to the right business before saying anything specific. Do not assume Latron Price is the owner; that is a licence contact field. Do not mail 126 Forest Parkway without checking - directory listings put the trading name at 16 Forest Parkway, Building A.",
"Is Dry & Cold Storage, Inc. actually the operator behind coldstorageatlanta.com? What is the real square footage, and does it clear 20,000 sq ft? Is it 126 or 16 Forest Parkway - or both? Why was the state licence issued fresh in April 2026? Owned or leased? What share of revenue is distressed/spot versus contracted? Who owns the trucks?"
],
[
"Hiemal Cold Storage (Hiemal Cold)",
"1) Georgia food establishment licence 5510629, first issued 15 August 2024 - this is a young operation. 2) The company advertises both blast freezing and rail service as Coming Soon, so it is still assembling core capability. 3) It runs its own fleet alongside local carrier relationships and offers full-load and LTL across the contiguous US, so freight is already a real part of the business.",
"Everything about the public record is thin - no square footage, no address on their own website, no capacity figures, no named staff, no customers. The two capabilities that would make it a credible PRW are not built yet. There is no evidence of an installed customer book. For a buyer this is early-stage risk rather than an underperforming asset with fixable problems.",
"Treat this as an information call, not an approach. Find out what the building actually is and how much of the business exists yet - and be willing to close the file quickly.",
"Hi, is this Tarrence Houston? My name is [X] - I'm buying one cold storage business in the Southeast to run myself. I came across Hiemal and honestly couldn't find much about the facility itself. Before I take up any more of your time, can I ask how big the building on 3rd Street is and whether the blast cells are in yet?",
"Do not pitch an acquisition on a first call - a business licensed in 2024 with Coming Soon capabilities is far more likely to be looking for customers or capital than an exit, and an acquisition approach will read as insulting. Do not assume Tarrence Houston is the owner; that is a licence contact field. Note the company misspells its own name as 'Heimal' in its website copy - do not repeat the misspelling back.",
"How large is the facility, and does it clear 20,000 sq ft? Owned or leased? What is the corporate entity and who owns it? Is there any installed customer base or is this still a start-up? When are blast freezing and rail actually scheduled? What refrigerant and what condition is the plant in? Is the company seeking investment rather than a sale?"
],
]
for b in briefs: ws.append(b)
finish(ws,len(cols),len(briefs)+1)
for r in range(2,len(briefs)+2): ws.row_dimensions[r].height=190

# ==================== TAB 3: Inferred_Contacts ====================
ws=wb.create_sheet("Inferred_Contacts")
cols=["company_name","person_name","person_title","inferred_email","pattern","pattern_evidence","confidence","verification_required","notes"]
ws.append(cols)
rows=[
["Eskimo Cold Storage, LLC","David Lathem","Active partner (co-owner)","dlathem@eskimocold.com","<first initial><lastname>@eskimocold.com",
 "Ten published addresses on https://www.eskimocold.com/contact all follow the same pattern with no exceptions: swilliams (Steve Williams), kreece (Karen Reece), nwilliams (Nick Williams), thicks (Tim Hicks), jcampbell (Jill Campbell), ewiley (Erica Wiley), abarbieri (Amanda Barbieri), tburess (Tina Buress), jdale (Jody Dale), msmith (Martha Smith).",
 "UNVERIFIED - PATTERN INFERENCE ONLY","Yes - verify with a third-party email validation tool before any send. Never use without verification.",
 "David Lathem is named as an active partner on https://www.eskimocold.com/our-story but does not appear in the published staff directory, which may mean he is a non-operating partner without a company mailbox. Deliverability is genuinely uncertain."],
["Eskimo Cold Storage, LLC","Jeff Reedy","Active partner (co-owner)","jreedy@eskimocold.com","<first initial><lastname>@eskimocold.com",
 "Same ten published addresses as above, from https://www.eskimocold.com/contact.",
 "UNVERIFIED - PATTERN INFERENCE ONLY","Yes - verify with a third-party email validation tool before any send. Never use without verification.",
 "Jeff Reedy is named as an active partner on https://www.eskimocold.com/our-story but is absent from the published staff directory. Same caveat as David Lathem."],
["Claxton Cold Storage, LLC","(none inferred)","-","-","<firstname>.<lastname>@claxtoncoldstorage.com",
 "Pattern is firmly established by nine published addresses at http://www.claxtoncoldstorage.com/contact.html (jim.warren, jeff.willoughby, vern.letson, jessica.fisher, gina.page, jerri.rush, rebekah.grimm, brittany.kenndey, krista.stevens).",
 "n/a","n/a",
 "No inference needed - every named person the company publishes already has a published address, including the President/GM. Recorded here only so the pattern is on file. CAUTION: three rows on that page pair a name with a different person's address, so the page is stale and any name-to-address mapping should be re-checked."],
["Thomasville Cold Storage, LLC","(none possible)","-","-","-",
 "No email address of any kind is published on https://thomasvillecold.com or in the GA Dept. of Agriculture licence record, so there is no pattern to infer from.",
 "n/a","n/a","Deliberately left empty. Constructing an address here would be a pure guess with zero supporting evidence."],
["Dry & Cold Storage, Inc.","(none possible)","-","-","-","No published email addresses found on coldstorageatlanta.com or in the licence record.","n/a","n/a","Deliberately left empty - no evidence base."],
["Hiemal Cold Storage","(none possible)","-","-","-","No published email addresses found on hiemalcold.com or in the licence record.","n/a","n/a","Deliberately left empty - no evidence base."],
]
for r in rows: ws.append(r)
finish(ws,len(cols),len(rows)+1)
ws.insert_rows(1)
ws["A1"]="UNVERIFIED PATTERN-INFERRED EMAIL ADDRESSES - NOT CONFIRMED, NOT FOR USE WITHOUT THIRD-PARTY VERIFICATION. These are deliberately kept off the Targets tab."
ws["A1"].font=Font(name=FONT,bold=True,size=11,color="9C0006")
ws["A1"].fill=PatternFill("solid",fgColor="FFC7CE")
ws.merge_cells(start_row=1,start_column=1,end_row=1,end_column=len(cols))
ws.freeze_panes="A3"; ws.auto_filter.ref="A2:%s%d"%(get_column_letter(len(cols)),len(rows)+2)
print("tabs 2-3 done")
wb.save(OUT)
