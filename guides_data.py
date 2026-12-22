# Guide articles for topical clusters. Body paragraphs are raw HTML
# (so they can carry contextual links to service and location pages).
# [[price]] and [[price_short]] are filled in from facts.py.
GUIDE_CLUSTERS = [
    ("Compliance & paperwork", ["what-is-a-waste-transfer-note", "how-to-check-a-waste-carrier-licence"]),
    ("Probate & bereavement", ["clearing-a-house-during-probate", "clearing-a-house-after-a-death", "house-clearance-checklist-for-executors", "what-happens-to-belongings-after-a-house-clearance"]),
    ("Planning & costs", ["how-much-does-a-house-clearance-cost", "how-long-does-a-house-clearance-take", "how-to-prepare-for-a-house-clearance", "do-i-need-to-be-there-for-a-house-clearance", "house-clearance-vs-skip-hire"]),
    ("Specialist clearances", ["how-to-help-clear-a-hoarders-home", "tenant-left-belongings-behind-landlord-guide"]),
]

GUIDES = [
{
"slug": "what-is-a-waste-transfer-note",
"cluster": "Compliance & paperwork",
"title": "What Is a Waste Transfer Note? | HouseClear",
"meta": "A waste transfer note records what waste was handed over, when and to whom. Who legally needs one, how long to keep it, and why householders should ask.",
"h1": "What is a waste transfer note?",
"lead": "The paperwork that shows who took your waste, who legally needs it, and why it is worth asking for even when you don't.",
"date": "2026-07-12",
"updated": "2026-12-21",
"body": [
("", [
 "<strong>A waste transfer note (WTN) is a written record of waste passing from one party to another: what it was, how much, when and where it was handed over, and who took it.</strong> Businesses, including landlords and letting agents, must complete one for non-hazardous waste and keep a copy. Householders do not have to, but it is the simplest evidence that you used a registered carrier.",
]),
("Do householders need a waste transfer note?", [
 "Not by law. <a href=\"https://www.naturalresourceswales.gov.uk/guidance-and-advice/environmental-topics/waste-management/disposing-of-your-household-waste?lang=en\" rel=\"noopener\">Natural Resources Wales</a> is clear that a householder does not need to complete or keep one. What you do have is a <strong>duty of care</strong>: household waste may only be handed to someone authorised to take it, which normally means a registered waste carrier.",
 "If an unregistered operator takes your waste and it is fly-tipped, councils can trace it back to you. The fixed penalty for breaching the household duty of care is up to £600 in England and £300 in Wales. A waste transfer note, together with the carrier's registration number, helps show that you made the right checks.",
]),
("Who must have one", [
 "Any business handing over waste needs a note, and so does the business receiving it. That covers landlords and letting agents after an <a href=\"/services/end-of-tenancy-clearance/\">end of tenancy clearance</a>. Executors should ask for one and keep it with the estate paperwork after a <a href=\"/services/probate-house-clearance/\">probate clearance</a>.",
]),
("What a waste transfer note must include", [
 "A note describes the waste, its quantity and how it is contained, gives the date and place of transfer and the names and addresses of both parties, and shows the carrier's registration number. A digital note is as valid as a paper one. HouseClear emails you one on completion of every <a href=\"/services/house-clearance/\">house clearance</a>, whether or not the law requires it.",
]),
("How long should you keep it?", [
 "Businesses and landlords must keep waste transfer notes for at least two years. Householders have no set period, but keeping a digital copy for the same length of time costs nothing.",
]),
("What digital waste tracking changes", [
 "Since 1 October 2026, permitted waste sites in England and Wales have had to record the waste they receive in the government's <a href=\"https://www.gov.uk/government/publications/digital-waste-tracking-service/digital-waste-tracking-service\" rel=\"noopener\">digital waste tracking service</a>. Waste carriers are expected to follow from October 2027. The aim is a joined-up record of where waste goes, which makes it harder for rogue operators to hide.",
]),
("The simple rule", [
 "If a clearance or \"man and van\" quote does not mention a waste transfer note, ask. A legitimate operator will provide one without hesitation. You can also check any company's registration yourself in about a minute: see <a href=\"/guides/how-to-check-a-waste-carrier-licence/\">how to check a waste carrier licence</a>.",
]),
],
"faqs": [
 ("Is a digital waste transfer note legally valid?", "Yes. An electronic note has the same standing as a paper one, provided it contains the required information. HouseClear emails a digital note with every clearance."),
 ("Who is responsible if my waste is fly-tipped?", "Potentially you, if you gave it to someone who was not authorised to take it. The household duty of care means taking reasonable steps to use a registered carrier. Keeping the carrier's registration number and the waste transfer note helps show that you did."),
 ("Do landlords need a waste transfer note?", "Yes, treat it as a requirement. The householder exception is for people dealing with waste from their own home. A landlord or agent arranging a clearance should have a waste transfer note for it and keep it for at least two years."),
 ("Does a skip company give me a waste transfer note?", "Licensed skip firms provide the same kind of paperwork, and businesses must have it. If you are a householder, ask for it anyway, along with the firm's waste carrier registration number."),
],
"related_services": ["house-clearance", "end-of-tenancy-clearance"],
},
{
"slug": "how-to-check-a-waste-carrier-licence",
"cluster": "Compliance & paperwork",
"updated": "2026-12-22",
"title": "How to Check a Waste Carrier Licence | HouseClear",
"meta": "Before anyone removes waste from your property, check their registration on the public waste carrier register. Here's exactly how, in under a minute.",
"h1": "How to check a waste carrier licence",
"lead": "A one-minute check helps protect you from a fly-tipping fine. Here's exactly where to look and what to look for.",
"date": "2026-07-12",
"body": [
("", [
 "<strong>To check a waste carrier licence, ask the company for its registration number and look it up on the free public register: the <a href=\"https://environment.data.gov.uk/public-register/view/search-waste-carriers-brokers\" rel=\"noopener\">Environment Agency register</a> for firms registered in England, or the <a href=\"https://naturalresources.wales/permits-and-permissions/waste-carriers-brokers-and-dealers-public-register/\" rel=\"noopener\">Natural Resources Wales register</a> for firms registered in Wales.</strong> Anyone who transports waste as part of their business must be registered, so you can check any clearance company before it sets foot in the property.",
]),
("The check, step by step", [
 "Ask the company for its waste carrier registration number. A legitimate firm will volunteer it, and ours are [[licence_ea]] (Environment Agency) and [[licence_nrw]] (Natural Resources Wales). Search the register by that number or by company name, and confirm three things: the registration is <strong>current</strong>, it's an <strong>upper tier</strong> registration (required for carrying other people's waste as a business), and the registered name matches the company actually quoting you. A trading name may differ from the registered company: HouseClear, for example, is a trading name of Tidy Up Ltd, so that is the name to look for.",
 "Because HouseClear works on both sides of the border — from <a href=\"/house-clearance-chester/\">Chester</a> and <a href=\"/house-clearance-cheshire/\">Cheshire</a> across to <a href=\"/house-clearance-flintshire/\">Flintshire</a> and <a href=\"/house-clearance-denbighshire/\">Denbighshire</a> — we are registered with both regulators. One is enough by law: a registration with the Environment Agency, Natural Resources Wales or SEPA in Scotland is valid in all three countries, so what matters is that the firm is on one of the registers.",
]),
("Red flags worth acting on", [
 "No registration number offered; a number that doesn't appear on the register; a name mismatch between the register and the quote; prices dramatically below everyone else's (legal disposal has real costs — someone charging half the going rate is usually saving money at the tip you'll never see). Any of these is reason enough to choose someone else.",
 "Once you've verified the licence, the second piece of protection is the paperwork after the job — see our guide to <a href=\"/guides/what-is-a-waste-transfer-note/\">waste transfer notes</a> for what you should receive on completion.",
]),
],
"faqs": [
 ("What's the difference between upper and lower tier registration?", "Lower tier is mainly for organisations that only carry waste they produce themselves. A business that carries other people's waste, which includes every clearance company, needs upper tier registration. If a clearance firm shows you a lower tier certificate, that's a red flag."),
 ("Is the check really free?", "Yes. Both the Environment Agency and Natural Resources Wales registers are free public services, searchable by company name or registration number."),
 ("Should I check even for a small single-item collection?", "Yes — the duty of care applies to a single sofa exactly as it does to a full house. Small jobs are where unlicensed operators are most common."),
],
"related_services": ["house-clearance", "garage-clearance"],
},
{
"slug": "clearing-a-house-during-probate",
"cluster": "Probate & bereavement",
"updated": "2026-12-21",
"title": "Clearing a House During Probate: A Guide | HouseClear",
"meta": "When can you clear a house during probate? A practical guide for executors — timing, valuables, estate paperwork and managing it all from a distance.",
"h1": "Clearing a house during probate: a guide for executors",
"lead": "What executors need to know about timing, valuables, paperwork and getting a property cleared without putting a foot wrong.",
"date": "2026-07-12",
"body": [
("", [
 "<strong>As a general rule, a house should not be cleared until the executor or administrator has authority to deal with the estate and any valuation of the contents is complete.</strong> When someone dies, their home and its contents become part of the estate, and the executor (or administrator, where there's no will) becomes responsible for them. Clearing the property is often necessary before it can be sold or returned to a landlord, but the timing and the paperwork both matter more than in an ordinary clearance.",
]),
("When can the house be cleared?", [
 "In general, the contents shouldn't be cleared until the executor has authority to deal with the estate, and it's sensible to wait until any required valuation of the contents has been done — the value of household goods can form part of the estate for inheritance tax purposes. Many executors get the property quoted and a date pencilled in early, then confirm the booking once their solicitor gives the go-ahead. If you're unsure on timing, a two-minute call with the solicitor handling the estate settles it.",
 "Insurance is the other early job: unoccupied properties often need specialist cover, and insurers usually want to know the property is being actively managed — a documented, scheduled clearance helps demonstrate exactly that.",
]),
("Valuables, documents and keepsakes", [
 "A probate clearance should be a careful search as much as a removal job. Wills, share certificates, premium bonds, jewellery, cash and photographs turn up in lofts, coat pockets and biscuit tins constantly. Our <a href=\"/services/probate-house-clearance/\">probate house clearance</a> team sets aside documents and valuables as standard and hands them to the executor — it's the part of the job we treat most seriously.",
 "Where contents have resale value, an itemised offset against the clearance cost keeps the estate accounts clean: the invoice shows what was charged and what was credited, addressed to the estate if the solicitor prefers.",
]),
("Managing it from a distance", [
 "Executors frequently live nowhere near the property. A good clearance firm makes that irrelevant: keys collected from the solicitor or agent, photos before and after, keepsakes boxed for collection or delivery, and the property left swept and locked. We regularly run probate clearances this way across <a href=\"/house-clearance-cheshire/\">Cheshire</a>, <a href=\"/house-clearance-liverpool/\">Liverpool</a>, <a href=\"/house-clearance-wirral/\">the Wirral</a> and North Wales.",
 "If the loss is recent and the family isn't ready for a full clearance, a staged approach works well — our <a href=\"/services/bereavement-house-clearance/\">bereavement clearance</a> service is built around going at the family's pace. If the death was recent, start with <a href=\"/guides/clearing-a-house-after-a-death/\">what to do first after a death</a>.",
]),
],
"faqs": [
 ("Can I clear the house before probate is granted?", "Usually the safest course is to wait until you have authority to act and any contents valuation is complete. Quoting and provisionally booking in advance is fine — actually clearing before you have authority can cause problems, so confirm timing with the estate's solicitor."),
 ("Do house contents count for inheritance tax?", "Household and personal goods form part of the estate's value. For most estates the figure is modest, but items of real value (jewellery, art, antiques, vehicles) should be valued properly before disposal — flag anything notable to the solicitor first."),
 ("What paperwork should the estate keep from the clearance?", "The written quote, the final invoice (addressed to the estate if preferred), any itemised credit for resaleable contents, and the digital waste transfer note. Together they give the executor a complete, defensible record."),
 ("What if we find a will or important documents during the clearance?", "They go straight to the executor or solicitor. Our team is briefed to set aside all paperwork rather than judge relevance on the spot — sorting documents is the executor's call, not ours."),
],
"related_services": ["probate-house-clearance", "bereavement-house-clearance", "full-house-clearance"],
},
{
"slug": "what-happens-to-belongings-after-a-house-clearance",
"cluster": "Probate & bereavement",
"updated": "2026-12-21",
"title": "What Happens to Belongings After a Clearance? | HouseClear",
"meta": "Where do the contents of a cleared house go? How reputable firms sort donation, resale, recycling and disposal — and why it matters to families.",
"h1": "What happens to belongings after a house clearance?",
"lead": "For many families this is the question that matters most — here's honestly where everything goes.",
"date": "2026-07-12",
"body": [
("", [
 "<strong>After a house clearance, reusable items are donated or resold, recyclable materials are separated at licensed sites, and only what is left goes for disposal. Keepsakes, documents and valuables go back to the family.</strong> A responsible clearance is really a sorting operation, and understanding it often brings genuine comfort to families clearing a loved one's home — the things that filled a life don't simply vanish into landfill.",
]),
("Reuse comes first", [
 "Good-quality furniture, kitchenware, books, tools and clothing are donated to charities or rehomed through resale. Charities have standards — upholstered furniture needs fire labels, electricals need testing — so not everything can be donated, but a surprising amount can. On a typical <a href=\"/services/house-clearance/\">house clearance</a> we'd expect a meaningful share of the load to go on to another home rather than a tip.",
 "If a particular charity mattered to the person whose home is being cleared, say so when you book — where practical we'll direct donatable items there. Families tell us this small detail matters a great deal, particularly during a <a href=\"/services/bereavement-house-clearance/\">bereavement clearance</a>.",
]),
("Recycling next", [
 "What can't be reused is separated at licensed transfer stations: metals, timber, cardboard, textiles and electricals each have recovery routes. Fridges and freezers contain gases that legally require specialist processing. Sofas and armchairs that are no longer fit to reuse have to be incinerated rather than recycled or landfilled if they contain certain banned fire-retardant chemicals, and most are treated that way. Mattresses increasingly go to dedicated recycling plants rather than landfill.",
]),
("Disposal last — and documented", [
 "Only what's left after reuse and recycling goes for disposal, and your digital waste transfer note records what we took and when (here's <a href=\"/guides/what-is-a-waste-transfer-note/\">what that document is and why you should keep it</a>). If a clearance quote seems suspiciously cheap, this sorting work is usually what's being skipped — and a load nobody sorts is one where good items are thrown away.",
]),
("Keepsakes are never 'contents'", [
 "Photographs, letters, medals, jewellery and documents are set aside as we work, whatever the job. Some things are easy to overlook, such as the old brown-glazed pottery made in <a href=\"/house-clearance-buckley/\">Buckley</a>, so ask before throwing them out. Anything of sentimental or financial value goes back to the family or executor — on probate work it's a formal part of the service, described in our <a href=\"/guides/clearing-a-house-during-probate/\">probate clearance guide</a>.",
]),
],
"faqs": [
 ("What happens to belongings after a house clearance?", "Reusable furniture, kitchenware, books and clothing are donated to charities or rehomed through resale; recyclable materials — metals, timber, cardboard, textiles and electricals — are separated at licensed transfer stations; and only what is left goes for disposal, recorded on a digital waste transfer note. Keepsakes, documents and valuables are set aside and returned to the family before anything leaves the property."),
 ("Can I ask for items to go to a specific charity?", "Yes — tell us when you book. Where the charity accepts the items and collection logistics allow, we'll direct donatable goods there and let you know what went."),
 ("Do you sell items you clear?", "Where contents have resale value, yes — and that value is offset against your quote and shown on your paperwork, which is particularly useful for estates. Nothing is quietly skimmed; the credit is itemised."),
 ("What genuinely can't be reused or recycled?", "Soiled soft furnishings, furniture without fire labels in poor condition, broken particleboard items and general accumulated waste typically can't be rehomed. They're disposed of at licensed facilities, documented on your waste transfer note."),
],
"related_services": ["bereavement-house-clearance", "house-clearance", "hoarder-house-clearance"],
},
{
"slug": "how-much-does-a-house-clearance-cost",
"cluster": "Planning & costs",
"title": "House Clearance Cost: Prices from [[price_short]] | HouseClear",
"meta": "HouseClear house clearances start at [[price]]. What's included, what moves the price up or down, and how to get a fixed quote.",
"updated": "2026-12-22",
"h1": "How much does a house clearance cost?",
"lead": "HouseClear house clearances start at [[price]]. Above that, the way clearance pricing works is simple — here's what actually drives your quote.",
"date": "2026-07-12",
"body": [
("", [
 "<strong>House clearances with HouseClear start at [[price]].</strong> Larger or fuller properties are priced individually above that, and every quote is fixed before any work starts.",
]),
("What's included in the price", [
 "Every quote includes our insured team, all the lifting, loading and sorting, transport, disposal at licensed facilities, a digital waste transfer note and a VAT invoice. Reusable items are donated or resold rather than thrown away. Tipping fees and paperwork are included in the price we agree, not added on top.",
]),
("Prices at a glance", [
 "<table class=\"price-table\"><thead><tr><th scope=\"col\">Clearance</th><th scope=\"col\">Price including VAT</th></tr></thead><tbody><tr><th scope=\"row\">Single item, such as a sofa or washing machine</th><td>From [[item]]</td></tr><tr><th scope=\"row\">Van load, such as a <a href=\"/services/garage-clearance/\">garage</a>, <a href=\"/services/loft-clearance/\">loft</a> or <a href=\"/services/partial-house-clearance/\">a few rooms</a></th><td>[[van_low]] to [[van_high]]</td></tr><tr><th scope=\"row\"><a href=\"/services/house-clearance/\">House clearance</a></th><td>From [[price_short]]</td></tr></tbody></table>",
]),
("How larger clearances are priced", [
 "Above the starting price, clearance pricing is driven by <strong>volume</strong> — how much space the contents take up in the van — adjusted for access, item types and how much labour the job needs. That's why reputable firms quote from photos or a visit rather than reading a price off a chart: a three-bed house that's been half-emptied by family prices completely differently from an identical house with a full loft and garage.",
]),
("What moves the price up", [
 "More volume, obviously — but also difficult access (third-floor flats without lifts, long carries from parking), heavy or awkward single items like pianos and safes, items needing specialist disposal routes such as fridges and freezers, and properties in poor condition where the team needs protective handling. A <a href=\"/services/hoarder-house-clearance/\">hoarder clearance</a> is the clearest example: hoarded homes usually hold far more than they appear to.",
]),
("What moves the price down", [
 "Resaleable contents. Where furniture and household goods have genuine value, a good firm offsets it against the price — occasionally covering a large slice of the job. Clearing less costs less: if only certain rooms need emptying, a <a href=\"/services/partial-house-clearance/\">partial clearance</a> priced by volume beats paying for a whole-house service you don't need. If you are weighing up doing it yourself, see <a href=\"/guides/house-clearance-vs-skip-hire/\">house clearance vs skip hire</a>.",
]),
("Fixed quote vs hourly rate", [
 "Insist on a fixed quote. Hourly-rate clearances create an incentive for slow work, and the final bill is a surprise by design. A fixed price from photos or a walk-round means the number you agree is the number you pay — it's how we quote every <a href=\"/services/full-house-clearance/\">full house clearance</a>, and it's why we ask for photos or a quick visit rather than guessing.",
 "Beware, too, of quotes dramatically below the rest: legal disposal costs real money, and the discount usually comes out of the disposal step. Our guides on <a href=\"/guides/how-to-check-a-waste-carrier-licence/\">checking a waste carrier licence</a> and <a href=\"/guides/what-is-a-waste-transfer-note/\">waste transfer notes</a> explain the protection you should expect at any price.",
]),
("Getting an accurate quote quickly", [
 "Photos of each room (including loft, garage and garden if they're in scope) usually get you a fixed price from us the same day. Most jobs then take 6 to 8 hours: see <a href=\"/guides/how-long-does-a-house-clearance-take/\">how long a house clearance takes</a>. Prefer a visit? They're free and without obligation anywhere in our coverage area, from <a href=\"/house-clearance-chester/\">Chester</a> and <a href=\"/house-clearance-northwich/\">Northwich</a> to <a href=\"/house-clearance-rhyl/\">Rhyl</a> and <a href=\"/house-clearance-liverpool/\">Liverpool</a>.",
]),
],
"faqs": [
 ("What is the cheapest house clearance you do?", "Our house clearances start at [[price]]. Smaller jobs cost less: single items start at [[item]] and van loads are [[van_low]] to [[van_high]], including VAT. Larger jobs are priced by volume, access and resale value, and the quote is fixed before we start."),
 ("Why won't clearance companies give a price over the phone without photos?", "Because volume drives the price and descriptions are unreliable — \"a few bits in the garage\" ranges from three boxes to a full double garage. Photos protect you as much as the company: they make the quote fixed rather than revisable on the day."),
 ("Is a house clearance cheaper than doing it myself with a skip?", "Sometimes. A skip can cost less if you do all the loading, but add any road permit, your own days of work, tip runs for items a skip can't take, and no resale offset. Our comparison guide covers when a skip is the better choice."),
 ("Can the value of the contents really cover the clearance?", "Occasionally, yes — where there's quality furniture or collectables in good condition. More typically it takes a worthwhile percentage off. Either way it should be itemised on your quote, not vaguely promised."),
 ("Do you charge to visit and quote?", "No. Visits are free and without obligation across our whole coverage area, and photo quotes usually come back the same day."),
],
"related_services": ["house-clearance", "full-house-clearance", "partial-house-clearance"],
},
{
"slug": "house-clearance-vs-skip-hire",
"cluster": "Planning & costs",
"updated": "2026-12-21",
"title": "House Clearance vs Skip Hire Compared | HouseClear",
"meta": "Skip hire or a clearance company? An honest comparison of cost, effort, permits, recycling and legal responsibility — and when a skip genuinely wins.",
"h1": "House clearance vs skip hire: an honest comparison",
"lead": "Sometimes a skip is the right call. Here's a straight comparison so you can pick the cheaper, easier option for your actual job.",
"date": "2026-07-12",
"body": [
("", [
 "<strong>A skip usually suits building waste you produce over days or weeks. A clearance team usually suits furniture and household contents, because the lifting, loading, sorting and disposal are included.</strong> Each genuinely wins in different situations — and as a clearance company we'd rather tell you honestly which is which than win a job that a skip would have done better.",
]),
("Where a skip wins", [
 "Ongoing DIY and renovation waste is skip territory: rubble, plasterboard, tiles and timber produced over days or weeks, filled as you go. If you have the muscle, the time, somewhere off-road to put the skip and a steady stream of heavy building waste, a skip is usually the economical choice.",
]),
("Where a clearance team wins", [
 "House contents. Furniture, bagged belongings, the contents of lofts and garages — anything that needs carrying <em>out</em> of a property benefits from a team who do the lifting, protect the doorframes and finish in hours rather than your whole weekend. There's no permit needed (a skip on the road needs a council permit; a van being loaded doesn't need a skip permit), no skip sitting on the drive attracting other people's rubbish, and crucially no resale blind spot: a skip turns a decent sofa into waste, while a clearance firm offsets sellable items against your price — something we cover in our <a href=\"/guides/how-much-does-a-house-clearance-cost/\">clearance cost guide</a>.",
 "Volume pricing also favours part loads. A skip costs the same whether you fill it or not; a <a href=\"/services/partial-house-clearance/\">partial clearance</a> or <a href=\"/services/garage-clearance/\">garage clearance</a> is priced on the space actually used.",
]),
("The legal angle applies to both", [
 "Whichever you choose, the householder's duty of care applies: your waste must go to licensed facilities, and you should be able to prove it. Licensed skip firms and licensed clearance companies both provide that assurance — unlicensed \"cheap man and van\" operators are the option to avoid entirely. One minute on the public register settles it: <a href=\"/guides/how-to-check-a-waste-carrier-licence/\">here's how to check a waste carrier licence</a>.",
]),
("The quick rule of thumb", [
 "Building waste you produce gradually: skip. Property contents you need gone: clearance team. Mixed job? Get both prices — our quotes are free, fixed and usually same-day anywhere from <a href=\"/house-clearance-wrexham/\">Wrexham</a> to <a href=\"/house-clearance-wirral/\">the Wirral</a>, so comparing costs you nothing.",
]),
],
"faqs": [
 ("Do I need a permit for a skip?", "If the skip sits on a public road, yes — permits come from the council, cost varies by authority, and the skip company usually arranges it for a fee. Skips on private driveways don't need one. A clearance van doesn't need a skip permit, though some streets need a parking permit or loading bay, which we plan in advance."),
 ("Which is faster?", "For house contents, a clearance team by a distance: a typical part load is gone in an hour or two, and most full houses are cleared in a day. A skip route takes as long as your own loading does, plus delivery and collection scheduling."),
 ("Is it true skips can't take certain items?", "Yes — fridges, freezers, sofas, mattresses, paint, tyres and electricals are commonly banned or surcharged in skips because they need separate disposal routes. A clearance company handles those routes as part of the job."),
],
"related_services": ["partial-house-clearance", "garage-clearance", "loft-clearance"],
},
{
"slug": "house-clearance-checklist-for-executors",
"cluster": "Probate & bereavement",
"updated": "2026-12-21",
"title": "House Clearance Checklist for Executors | HouseClear",
"meta": "A step-by-step checklist for executors arranging a house clearance — before, during and after, from valuables and paperwork to the waste transfer note.",
"h1": "House clearance checklist for executors",
"lead": "Everything to tick off before, during and after clearing an estate property — in the order that keeps you covered.",
"date": "2026-08-26",
"body": [
("", [
 "<strong>The order that keeps an executor covered is: confirm your authority to act, check the insurance, have the contents valued if needed, let the family choose keepsakes, then book a registered clearance company and keep its paperwork.</strong> The common mistakes are clearing too early, missing documents, or leaving the estate without the records it needs. It pairs with our fuller guide to <a href=\"/guides/clearing-a-house-during-probate/\">clearing a house during probate</a>, which covers the timing rules in more depth.",
]),
("Before you book anything", [
 "<strong>Confirm your authority to act.</strong> Generally the contents should not be cleared until you have authority to deal with the estate — a quick confirmation with the solicitor settles when you can proceed. Quoting and pencilling a date in advance is fine; clearing before you have authority is the mistake to avoid.",
 "<strong>Check the insurance.</strong> Unoccupied properties usually need specialist cover, and insurers like to see the property actively managed. A scheduled, documented clearance supports exactly that.",
 "<strong>Have the contents valued if needed.</strong> Household goods form part of the estate's value, and anything notable — jewellery, art, antiques, vehicles — should be valued before disposal. Flag these to the solicitor first.",
 "<strong>Do the family walk-through.</strong> Before any clearance, give family members the chance to identify keepsakes they want. Photograph rooms as a record — it prevents disagreements later and takes ten minutes.",
]),
("Choosing the clearance company", [
 "<strong>Verify the waste carrier licence</strong> on the public register — it takes under a minute and helps protect the estate from fly-tipping liability (our guide to <a href=\"/guides/how-to-check-a-waste-carrier-licence/\">checking a waste carrier licence</a> shows exactly how). <strong>Get a fixed, written quote</strong> priced by volume, not an hourly rate — see <a href=\"/guides/how-much-does-a-house-clearance-cost/\">how clearance pricing works</a>. <strong>Ask about contents offset:</strong> where furniture has resale value, a good firm credits it against the price, itemised — which keeps the estate accounts clean. And <strong>ask for the invoice to be addressed to the estate</strong> if the solicitor prefers.",
]),
("On clearance day", [
 "<strong>Brief the team on what stays.</strong> Anything staying with the property — carpets, curtains, appliances included in the sale — should be agreed in writing beforehand.",
 "<strong>Documents and valuables set aside.</strong> A reputable team will do this as standard: wills, certificates, premium bonds, photographs, jewellery and cash all go back to the executor, never into the load. This is a formal part of our <a href=\"/services/probate-house-clearance/\">probate house clearance</a> service.",
 "<strong>Meters and keys.</strong> Photograph meter readings once the property is empty, and confirm how keys are returned — to you, the agent or the solicitor.",
]),
("After the clearance — what the estate file should hold", [
 "Keep the written quote, the final invoice (addressed to the estate where preferred), the itemised credit for any resaleable contents, and the <a href=\"/guides/what-is-a-waste-transfer-note/\">digital waste transfer note</a>. Together they give you a complete, defensible record of how the contents were dealt with — exactly what a solicitor or co-beneficiary may later ask to see.",
 "If the property will sit empty afterwards, tell the insurer it has been cleared, keep the heating managed in winter, and arrange periodic checks — an empty, cleared house is easier to insure and easier to sell.",
]),
],
"faqs": [
 ("Can I clear the house myself instead of using a company?", "You can, though executors often underestimate the time and the disposal rules — household waste from an estate still falls under the duty of care, and tip restrictions on van loads catch people out. If you do it yourself, keep receipts and records; if you use a company, verify their licence and keep the waste transfer note."),
 ("What if the family disagrees about items in the house?", "Pause on the disputed items and clear around them. A photographed walk-through before the clearance, and keepsakes set aside rather than removed, prevents most disputes — and anything contested can be stored or left in place until the family agrees."),
 ("Should the clearance invoice be in my name or the estate's?", "Either works, but invoices addressed to the estate keep the accounts cleaner and make it simpler to reclaim the cost as an estate expense. Tell the clearance company when you book — we address invoices to the estate routinely."),
 ("How long does an estate clearance take?", "Most are cleared within a day; larger or heavily furnished properties may take two. The practical timeline is usually set by the paperwork before it — authority to act and any valuation — rather than the clearance itself."),
],
"related_services": ["probate-house-clearance", "bereavement-house-clearance", "full-house-clearance"],
},
]

from facts import fill
from guides_extra import EXTRA_GUIDES
GUIDES = fill(GUIDES + EXTRA_GUIDES)
