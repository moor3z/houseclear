# Unique copy for each service page. [[price]] is filled in from facts.py.
# "small_job": True shows the single-item and van-load prices on that page
# instead of the whole-house starting price.
from facts import fill

SERVICES = fill([
{
"slug": "house-clearance",
"sections": [
("Where we clear houses", [
  "We are based in Hawarden, on Deeside. Our main areas are <a href=\"/house-clearance-chester/\">Chester</a>, <a href=\"/house-clearance-flintshire/\">Flintshire</a>, <a href=\"/house-clearance-mold/\">Mold</a>, <a href=\"/house-clearance-buckley/\">Buckley</a>, <a href=\"/house-clearance-wrexham/\">Wrexham</a> and <a href=\"/house-clearance-prestatyn/\">Prestatyn</a>. Each page covers local access, parking and council rules. We also travel further across Cheshire, Merseyside and North Wales.",
]),
],
"name": "House Clearance",
"nav": "House Clearance",
"title": "House Clearance | Fast, Insured & Compliant | HouseClear",
"meta": "Professional house clearance across Cheshire, North Wales, Liverpool & the Wirral. Fully insured, licensed waste carrier, digital waste transfer notes.",
"h1": "Professional House Clearance Services",
"lead": "Full and part house clearances carried out by a respectful, fully insured local team — with responsible disposal and the paperwork to prove it.",
"intro": [
"Whether you are clearing a family home, preparing a property for sale, or handling a clearance on behalf of a client, HouseClear takes care of everything. Our team removes furniture, appliances, carpets, personal effects and general household contents, then leaves the property swept and ready for its next chapter.",
"We work with homeowners, landlords, estate agents, solicitors and housing providers across Cheshire, Flintshire, Denbighshire, Liverpool and the Wirral. Every job is priced clearly up front, and every load is disposed of responsibly — reusable items are donated, resold or recycled wherever possible.",
"You will receive a digital waste transfer note for your records, and a VAT invoice on completion. It is the simple, compliant way to clear a property without hiring skips or making endless tip runs."
],
"includes": [
"Full or partial clearance of houses, flats and bungalows",
"Furniture, appliances, carpets and general contents removed",
"Lofts, garages, sheds and gardens cleared on request",
"Items of value identified and offset against your quote where possible",
"Property left swept, tidy and ready for handover",
"Digital waste transfer note and VAT invoice provided"
],
"faqs": [
("How much does a house clearance cost?", "House clearances start at [[price]]. Above that, the price depends on volume, access and the items involved. Send us a few photos or a short video and we will give you a fixed quote, usually the same day. There are no hidden charges, and resaleable items can reduce the price."),
("How quickly can you clear a house?", "Most clearances are finished in a single day, usually 6 to 8 hours on site, and can be booked 2 to 3 days after you accept the quote. Urgent jobs can often be attended within 24 to 48 hours. If you are working to a completion date or tenancy deadline, tell us when you enquire."),
("What happens to the items you remove?", "We sort every load. Reusable furniture and goods are donated to local charities or resold, recyclable materials go to licensed recycling facilities, and only genuine waste goes for disposal. You receive a digital waste transfer note recording what we took and when."),
("Do I need to be at the property?", "No. Many of our clients are landlords, executors or family members who live elsewhere. We can collect keys from an agent, solicitor or neighbour, send photos during the clearance, and confirm completion remotely."),
("Are you licensed and insured?", "Yes. HouseClear is registered with both the Environment Agency ([[licence_ea]]) and Natural Resources Wales ([[licence_nrw]]), and carries full public liability insurance. We are happy to provide licence and insurance details with your quote — something we recommend asking of any clearance company."),
("Will you clear the property carefully and respectfully?", "Yes. Our uniformed, insured team protects floors, doorways and staircases while working, and sets aside any documents, photographs and valuables for you to keep. We work at your pace, whether it is a probate, bereavement or general clearance.")
],
"related": ["full-house-clearance", "partial-house-clearance", "probate-house-clearance", "flat-clearance"],
},
{
"slug": "probate-house-clearance",
"name": "Probate House Clearance",
"nav": "Probate Clearance",
"title": "Probate House Clearance for Executors | HouseClear",
"meta": "Probate house clearance for executors, families and solicitors. Sensitive, fully documented, with invoices addressed to the estate. Free quotes.",
"h1": "Probate House Clearance",
"lead": "A careful, fully documented clearance service for executors, families and solicitors managing an estate.",
"sections": [
("Probate house clearance in Chester and Cheshire", [
"Chester has a large stock of period and listed homes, and probate clearances make up a big share of our work in the city and across Cheshire and Flintshire. We work to completion dates set by local conveyancers, collect and return keys through solicitors and estate agents, and can visit, quote and hold a date before the grant of probate so the clearance happens promptly once the executor can act.",
"See our <a href=\"/house-clearance-chester/\">Chester house clearance</a>, <a href=\"/house-clearance-flintshire/\">Flintshire</a> and <a href=\"/house-clearance-cheshire/\">Cheshire</a> pages for the areas we cover, or <a href=\"/house-clearance-prestatyn/\">house clearance in Prestatyn</a> if you are dealing with a property on the North Wales coast from a distance."]),
("For solicitors and executors", [
"We can be instructed directly by a firm on behalf of an estate. On request we provide a written quote on letterhead, an itemised valuation of resaleable contents offset against the cost, VAT invoices addressed to the estate, a digital waste transfer note for the file, and before-and-after photos for executors who cannot attend.",
"Practical reading for executors: <a href=\"/guides/clearing-a-house-during-probate/\">clearing a house during probate</a>, the <a href=\"/guides/house-clearance-checklist-for-executors/\">house clearance checklist for executors</a>, and <a href=\"/guides/what-is-a-waste-transfer-note/\">what a waste transfer note is</a>."]),
],
"intro": [
"Clearing a property during probate carries responsibilities that an ordinary clearance does not. Executors need items handled correctly, paperwork kept in order, and a service that can work to the timescales of solicitors and estate agents. HouseClear provides exactly that.",
"Our team searches carefully as we clear — setting aside documents, photographs, jewellery, and anything of sentimental or financial value we find, so nothing important is lost. Items with resale value can be itemised and offset against the cost of the clearance, which many executors find helpful when accounting to the estate.",
"We regularly work directly with solicitors and probate professionals across Chester, Liverpool, North Wales and the Wirral, providing quotes on letterhead, VAT invoices addressed to the estate, and digital waste transfer notes for the file."
],
"includes": [
"Careful search for documents, valuables and keepsakes during clearance",
"Itemised valuation of resaleable contents on request",
"Direct liaison with solicitors, executors and estate agents",
"Key collection and remote management for out-of-area executors",
"VAT invoices addressed to the estate for probate accounting",
"Digital waste transfer notes for complete compliance records"
],
"faqs": [
("Can you clear a property before probate is granted?", "In most cases the property should not be cleared until the executor has authority to act, but we can visit, quote and reserve a date in advance so the clearance happens promptly once you are ready. If you are unsure, we recommend confirming timing with your solicitor first."),
("What if you find valuables or important documents?", "We set them aside and hand them to the executor or nominated contact. Our team is briefed to look out for paperwork, photographs, jewellery, cash and anything of obvious sentimental value — it is a standard part of every probate clearance we carry out."),
("Can you provide paperwork for the estate?", "Yes. You will receive a written quote, a VAT invoice that can be addressed to the estate, and a digital waste transfer note. If resaleable items reduce the cost, we itemise this so the estate accounts are straightforward."),
("We live far from the property — can you handle it remotely?", "Yes, this is very common. We can collect keys from a solicitor, agent or neighbour, send you photos before and after, and return keys on completion. Many probate clearances are managed entirely by phone and email."),
("Do you work with solicitors directly?", "We do. Several law firms across Cheshire and Merseyside instruct us directly on behalf of estates. We are happy to be named as the clearance contractor and to invoice the estate via the firm.")
],
"related": ["bereavement-house-clearance", "house-clearance", "full-house-clearance", "partial-house-clearance"],
},
{
"slug": "bereavement-house-clearance",
"sections": [
("If the loss is recent", [
"There is no need to rush. Our guide to <a href=\"/guides/clearing-a-house-after-a-death/\">clearing a house after a death</a> covers what to do in the first weeks, before any clearance is booked. When you are ready, our local pages explain how we work in <a href=\"/house-clearance-chester/\">Chester</a>, <a href=\"/house-clearance-mold/\">Mold</a>, <a href=\"/house-clearance-prestatyn/\">Prestatyn</a> and the other areas we cover."]),
],
"name": "Bereavement House Clearance",
"nav": "Bereavement Clearance",
"title": "Bereavement House Clearance Cheshire & N. Wales | HouseClear",
"meta": "Respectful bereavement house clearance across Chester, Cheshire, North Wales, Liverpool & the Wirral. A patient, discreet local team. Free quotes.",
"h1": "Bereavement House Clearance",
"lead": "Clearing a loved one's home is never easy. Our team works patiently, discreetly and entirely at your pace.",
"intro": [
"When someone close to you passes away, the practical task of clearing their home can feel overwhelming. There is no right timescale — some families want the property cleared quickly, others need time to go through belongings first. HouseClear works around you, not the other way round.",
"Our team is experienced in bereavement clearances and understands what these jobs really involve. We take genuine care with personal belongings, set aside photographs, letters and keepsakes we come across, and treat every home as if the family were standing beside us.",
"Where items can go on to be useful, we make sure they do — good furniture and household goods are donated to local charities or rehomed rather than thrown away, which many families tell us matters a great deal."
],
"includes": [
"A patient, respectful team — no rushing, no pressure",
"Keepsakes, photographs and documents set aside as we work",
"Donation of good-quality items to local charities where possible",
"Flexible scheduling, including part-clearances over several visits",
"Discreet, unmarked options available on request",
"All paperwork handled — waste transfer notes and VAT invoices"
],
"faqs": [
("We're not ready to clear everything yet — can you do it in stages?", "Of course. Many families ask us to clear one room at a time, or to remove furniture first and return for the rest later. We will work at whatever pace suits you, and there is no charge for splitting the job across visits."),
("Can family keep certain items?", "Absolutely. Before we start, we walk the property with you (or work from your list) so anything the family wants to keep is clearly identified and left untouched, or moved to one room for collection."),
("Will belongings just be thrown away?", "No. We sort everything we remove. Good furniture, clothing and household items are donated to charity or rehomed, recyclables are recycled, and only genuine waste is disposed of. If you would like items to go to a specific charity, tell us and we will do our best."),
("Can you clear the house if we live elsewhere?", "Yes. We regularly clear properties for families who live in another part of the country. We can collect keys locally, send photos throughout, and confirm when the property is clear and locked."),
("How soon can you come?", "Usually within a few days, and sooner if the situation is urgent — for example, if a rental property or care home room needs to be returned. Equally, if you need to book weeks ahead, we will hold the date.")
],
"related": ["probate-house-clearance", "house-clearance", "partial-house-clearance", "full-house-clearance"],
},
{
"slug": "partial-house-clearance",
"small_job": True,
"sections": [
("Part clearance or skip?", [
"A skip suits building waste you produce over days or weeks. For furniture and household contents a part clearance is usually less work. Our guide compares <a href=\"/guides/house-clearance-vs-skip-hire/\">house clearance and skip hire</a> in detail. If you would rather use the tip, check the council's rules first: our <a href=\"/house-clearance-buckley/\">Buckley</a> and <a href=\"/house-clearance-wrexham/\">Wrexham</a> pages explain what the local recycling centres accept."]),
],
"name": "Partial House Clearance",
"nav": "Partial Clearance",
"title": "Partial House Clearance | Rooms & Part Loads | HouseClear",
"meta": "Partial house clearance — single rooms, part loads and selected items removed. Ideal before moves, renovations and downsizing. Fully insured. Free quotes.",
"h1": "Partial House Clearance",
"lead": "Just need certain rooms or items cleared? We remove exactly what you want gone — nothing more.",
"intro": [
"Not every clearance is a whole house. Perhaps you are downsizing and only need the spare room and garage emptied, decluttering before a house sale, or removing old furniture ahead of a renovation. Our partial clearance service removes only the items you choose.",
"You show us (or send photos of) what needs to go, we give you a fixed price for those items, and we remove them carefully — protecting floors and doorways as we work. Everything else in the home stays exactly where it is.",
"It is a flexible alternative to hiring a skip: no skip permit, no loading it yourself, and no skip sitting on the drive for a week. We load, sweep up and leave the same day."
],
"includes": [
"Single rooms, part loads or individual item removal",
"Ideal for downsizing, decluttering and pre-sale tidy-ups",
"Floors and doorways protected during removal",
"Sofas, beds, wardrobes, white goods and awkward items handled",
"No skip permit, no loading and nothing left on the drive",
"Same-day sweep-up and responsible disposal"
],
"faqs": [
("Is there a minimum charge?", "Yes. Single items, such as an old sofa or a washing machine, start at [[item]] including VAT. Van loads are [[van_low]] to [[van_high]] including VAT, depending on how much there is to take."),
("How does pricing work for a part clearance?", "Send us photos or a list of what needs to go and we will quote a fixed price. Because we charge by volume rather than by time, the price you are quoted is the price you pay."),
("Can you take items from upstairs or awkward spaces?", "Yes — that is a normal day for us. We dismantle beds and wardrobes where needed, protect the staircase and walls, and have the equipment to handle heavy or awkward pieces safely."),
("Is a part clearance cheaper than a skip?", "It depends on the load. Our van loads are [[van_low]] to [[van_high]] including VAT, and that covers the lifting, loading, sorting and disposal. A skip can cost less if you are happy to load it yourself, so compare it with any road permit, your own time and the items a skip cannot take."),
("Can you separate items for charity?", "Gladly. Tell us which items you would like donated and we will keep them separate from waste. Good furniture in clean condition is usually rehomed through local charities.")
],
"related": ["full-house-clearance", "house-clearance", "garage-clearance", "loft-clearance"],
},
{
"slug": "full-house-clearance",
"sections": [
("How long it takes and what it costs", [
"Most full clearances take 6 to 8 hours on site and finish the same day. Prices start at [[price]]. See <a href=\"/guides/how-long-does-a-house-clearance-take/\">how long a house clearance takes</a> and <a href=\"/guides/how-much-does-a-house-clearance-cost/\">how much a house clearance costs</a>. For parking and access where the house is, see our pages for <a href=\"/house-clearance-chester/\">house clearance in Chester</a>, <a href=\"/house-clearance-wrexham/\">Wrexham</a> and <a href=\"/house-clearance-flintshire/\">Flintshire</a>."]),
],
"name": "Full House Clearance",
"nav": "Full Clearance",
"title": "Full House Clearance | Cleared & Swept | HouseClear",
"meta": "Complete house clearance from loft to garden — every room emptied, swept and ready for sale or new tenants. Licensed, insured & compliant. Free quotes.",
"h1": "Full House Clearance",
"lead": "Every room emptied — loft to garden — and the property left swept, tidy and ready for what comes next.",
"intro": [
"A full house clearance means exactly that: we clear the entire property, including lofts, garages, sheds, outbuildings and gardens if required. Furniture, appliances, carpets, curtains, kitchenware, personal effects — everything is removed, sorted and disposed of responsibly.",
"Full clearances are the backbone of our work for executors, landlords and sellers across Cheshire, North Wales, Liverpool and the Wirral. Most average-sized homes are cleared in a single day by our own uniformed team, with larger properties scheduled over two.",
"Once the property is empty, we sweep through and can arrange extras such as carpet removal so it is genuinely ready for handover, viewings or refurbishment — not just emptied."
],
"includes": [
"Complete clearance of every room, top to bottom",
"Lofts, garages, sheds, outbuildings and gardens included on request",
"Carpets, curtains and fixtures removed if required",
"Resaleable contents offset against your quote where possible",
"Property swept and left presentation-ready",
"Full compliance paperwork on completion"
],
"faqs": [
("How long does a full house clearance take?", "A typical two or three bedroom home is cleared in one day, usually 6 to 8 hours on site. Larger properties, or homes with very full lofts and garages, may take two. We confirm the timescale with your quote so you can plan handovers and viewings with confidence."),
("Do you clear absolutely everything?", "Yes — unless you tell us otherwise. Anything you want kept is identified before we begin and either left in place or set aside. Everything else, including carpets and curtains if requested, is removed."),
("Can the value of the contents reduce the price?", "Often, yes. Where furniture or contents have genuine resale value, we offset that against the cost of the clearance and show it clearly on your quote. Occasionally contents value covers a significant part of the job."),
("What condition is the property left in?", "Empty and swept as standard. We are not a cleaning company, but the property is left tidy and presentable — suitable for viewings, inventory checks or trades starting work."),
("Can you work to a completion or tenancy deadline?", "Yes, deadlines are normal in this line of work. Tell us your key date and we will book the clearance with time to spare, and keep you updated on the day.")
],
"related": ["house-clearance", "probate-house-clearance", "end-of-tenancy-clearance", "hoarder-house-clearance"],
},
{
"slug": "hoarder-house-clearance",
"sections": [
("If you are helping someone who hoards", [
"Where the person still lives in the home, their agreement comes first. Our guide on <a href=\"/guides/how-to-help-clear-a-hoarders-home/\">how to help clear a hoarder's home</a> covers safety, small steps and when to bring in a team. We visit discreetly across the area, including <a href=\"/house-clearance-wrexham/\">Wrexham</a>, <a href=\"/house-clearance-buckley/\">Buckley</a> and <a href=\"/house-clearance-mold/\">Mold</a>."]),
],
"name": "Hoarder House Clearance",
"nav": "Hoarder Clearance",
"title": "Hoarder House Clearance | Discreet Local Team | HouseClear",
"meta": "Discreet, non-judgemental hoarder house clearance across Cheshire, North Wales, Liverpool & the Wirral. Experienced team, unmarked options, free quotes.",
"h1": "Hoarder House Clearance",
"lead": "A discreet, non-judgemental team experienced in clearing heavily cluttered and hoarded properties.",
"intro": [
"Hoarded properties need more than a standard clearance — they need patience, discretion and a team that has genuinely done this before. HouseClear clears heavily cluttered homes for families, landlords, housing associations and care professionals, and we do it without judgement.",
"Every hoarder clearance starts with an honest assessment. We visit (or work from photos where access is difficult), agree what is being kept, and plan the clearance room by room. Important documents, money, photographs and valuables are set aside as we work — they are found in almost every hoarded property, and we treat finding them as part of the job.",
"Where the property owner is involved, we work at their pace and keep them in control of decisions. Where the property is being cleared after a resident has moved on or passed away, we work efficiently and keep the family informed throughout."
],
"includes": [
"Experienced, non-judgemental uniformed team",
"Unmarked vehicles available for discreet clearances",
"Documents, cash, photos and valuables set aside as found",
"Room-by-room clearance plans for heavily loaded properties",
"Safe handling of soiled and heavy waste",
"Coordination with families, landlords and support workers"
],
"faqs": [
("Will your team be discreet?", "Yes. We understand the sensitivity around hoarded properties. Our team never discusses jobs locally, and unmarked vehicles are available on request so neighbours simply see a removal in progress."),
("How do you price a hoarder clearance?", "By volume, after seeing the property or detailed photos. Hoarded homes hold more than they appear to, so we quote honestly rather than optimistically — the price we agree is the price you pay, even if the job takes longer than expected."),
("How long does a hoarder clearance take?", "Usually 2 to 3 days, depending on how full the property is and how much searching is needed. We confirm the timescale with your quote, and the work can be done in stages if that suits the household better."),
("What if there are valuables buried in the clutter?", "We expect there to be. Our team checks bags, boxes, drawers and pockets as we clear, and everything of value — money, jewellery, documents, photographs — is collected and handed over. It is one of the most important parts of a hoarder clearance done properly."),
("Can the occupier be involved in decisions?", "Absolutely, and where the occupier is present we would encourage it. We can work alongside them, checking items before they are removed, and take breaks whenever needed. Rushing rarely helps anyone in these situations."),
("Can you deal with soiled or unpleasant waste?", "Yes. Our team is equipped for properties in poor condition, including soiled items, expired food and general neglect. Everything is bagged, removed and disposed of at licensed facilities.")
],
"related": ["full-house-clearance", "house-clearance", "partial-house-clearance", "end-of-tenancy-clearance"],
},
{
"slug": "garage-clearance",
"sections": [
("Asbestos in older garages", [
  "Some older garage roofs and panels contain asbestos cement, which cannot go in with a normal clearance. Leave it alone and tell us when you ask for a quote. In Flintshire, residents can book it in at two council sites, including the one in <a href=\"/house-clearance-buckley/\">Buckley</a>. Garages, workshops and outbuildings are also covered on our <a href=\"/house-clearance-mold/\">Mold</a> and <a href=\"/house-clearance-flintshire/\">Flintshire</a> pages.",
]),
],
"small_job": True,
"name": "Garage Clearance",
"nav": "Garage Clearance",
"title": "Garage Clearance | Junk & Bulky Items | HouseClear",
"meta": "Garage clearance across Cheshire, North Wales, Liverpool & the Wirral. Old tools, paint, timber, bikes and years of junk removed and recycled.",
"h1": "Garage Clearance",
"lead": "Years of accumulated tools, timber, paint tins and forgotten boxes — cleared in a couple of hours.",
"intro": [
"Garages have a way of filling themselves. Old tools, half-used paint, offcuts of timber, broken bikes, boxes that never got unpacked from the last move — until one day the car does not fit any more. Our garage clearance service deals with all of it in a single visit.",
"We clear attached garages, detached garages and blocks, sorting as we load: metals and timber for recycling, usable tools and bikes for rehoming, and genuine junk for licensed disposal. Paints and certain chemicals need special handling, and we will advise on those honestly when we quote.",
"Garage clearances are often booked alongside a house or garden clearance, but plenty of customers book them alone — usually before a house move or simply to reclaim the space."
],
"includes": [
"Attached and detached garages, carports and storage blocks",
"Tools, timber, metal, bikes and bulky junk removed",
"Metals and timber separated for recycling",
"Usable tools and equipment rehomed where possible",
"Advice on paint, chemicals and other special-handling items",
"Floor swept and space left genuinely usable"
],
"faqs": [
("How much does a garage clearance cost?", "Van loads are [[van_low]] to [[van_high]] including VAT, depending on how much there is to take. If you only have one item to move, prices start at [[item]] including VAT. Send photos and we will give you a fixed quote, usually the same day."),
("How long does a garage clearance take?", "Most single garages are cleared in one to two hours. Doubles and heavily loaded garages take a little longer, but almost all are finished the same morning or afternoon we arrive."),
("Can you take paint, oil and chemicals?", "Part-used paint and household chemicals need licensed hazardous handling, which we can arrange or advise on — some items are best taken to your local household waste recycling centre free of charge, and we will tell you honestly which is cheaper for you."),
("Do you take metal and scrap?", "Yes, and it works in your favour — scrap metal has value, and we reflect that in your quote. Timber and cardboard are also separated for recycling rather than thrown in with general waste."),
("What about heavy items like workbenches and machinery?", "No problem. We bring the manpower and equipment for heavy lifting, and we can dismantle benches, shelving and racking as part of the job."),
("Can you clear the garage while I'm at work?", "Yes, as long as we can access the garage safely. Many customers leave the garage unlocked or leave a key with a neighbour, and we send photos of the cleared space when we are done.")
],
"related": ["loft-clearance", "partial-house-clearance", "full-house-clearance", "house-clearance"],
},
{
"slug": "loft-clearance",
"small_job": True,
"name": "Loft Clearance",
"nav": "Loft Clearance",
"title": "Loft Clearance | Attics Emptied Safely | HouseClear",
"meta": "Loft and attic clearance across Cheshire, North Wales, Liverpool & the Wirral. Safe removal of stored items before moves, conversions and insulation.",
"h1": "Loft Clearance",
"lead": "We do the climbing, the carrying and the sorting — your loft emptied safely without you lifting a thing.",
"intro": [
"Clearing a loft yourself means hours on a ladder passing boxes down one at a time. Our team does it safely and quickly — we bring our own ladders and lighting, board-walk carefully across joists where needed, and carry everything down and out to the van.",
"Loft clearances are most often booked before a house sale, a loft conversion, or new insulation being fitted, and during probate clearances where decades of stored belongings need sorting. We check boxes for photographs, documents and valuables as we go, so nothing important leaves the house unnoticed.",
"Old suitcases, Christmas decorations, cot beds, water tanks, offcut carpet — whatever is up there, it comes down, gets sorted, and is donated, recycled or disposed of properly."
],
"includes": [
"Safe access with our own ladders, lighting and crawl boards",
"Everything carried down and loaded — no lifting for you",
"Boxes checked for photos, documents and valuables",
"Old water tanks and boarded storage removed on request",
"Ideal preparation for conversions, insulation and house sales",
"Loft left empty and swept where boarded"
],
"faqs": [
("Is it safe to clear a loft that isn't boarded?", "Yes — our team uses crawl boards to spread weight across the joists and works carefully around wiring and pipework. It is far safer than balancing on joists yourself, and it is something we do week in, week out."),
("Can you remove an old cold water tank?", "Usually, yes. Redundant tanks can often be cut down and removed through the hatch. We will confirm when we see it — occasionally very large tanks pre-date the hatch and need a different approach, and we will tell you honestly if so."),
("Will you check boxes before disposing of them?", "Yes, as standard. Lofts are where photographs, paperwork and keepsakes end up, so we open and check boxes as we clear, setting aside anything that looks personal or valuable for you to review."),
("How much does a loft clearance cost?", "Van loads are [[van_low]] to [[van_high]] including VAT, depending on how much there is to take. If you only have one item to move, prices start at [[item]] including VAT. Send photos and we will give you a fixed quote, usually the same day."),
("How long does a loft clearance take?", "Most domestic lofts are cleared in one to three hours depending on how full they are and how easy the access is. We will give you a time estimate with your quote."),
("Can you clear the loft as part of a full house clearance?", "Of course — lofts are included in our full house clearance service whenever you ask. Booking them together is cheaper than two separate visits.")
],
"related": ["garage-clearance", "partial-house-clearance", "full-house-clearance", "house-clearance"],
},
{
"slug": "flat-clearance",
"name": "Flat Clearance",
"nav": "Flat Clearance",
"title": "Flat Clearance & Apartment Clearances | HouseClear",
"sections": [
("Flat clearances in Liverpool, Chester and the Wirral", [
"Most of our flat clearances are in Liverpool city centre blocks, converted terraces and city-centre flats in Chester, and apartments across the Wirral and North Wales coast. Our <a href=\"/house-clearance-chester/\">Chester page</a> covers access above the Rows, and our <a href=\"/house-clearance-prestatyn/\">Prestatyn page</a> covers retirement flats. Whether it is a studio or a three-bed penthouse, the process is the same: a fixed quote from photos or a visit, access planned in advance, and the flat and communal areas left clean.",
"Flat clearances are priced by volume like any other clearance, with stairs, lift access and parking factored into the quote up front. See <a href=\"/guides/how-much-does-a-house-clearance-cost/\">how clearance prices work</a>."]),
("Apartment clearance: lifts, stairs and managing agents", [
"Apartment buildings come with rules. We book service lifts, send insurance details to managing agents ahead of time, work within permitted hours, and protect lift interiors and hallways as we go. If the building has no lift, we plan crew size around the stairs so the job still finishes on the day.",
"For landlords and letting agents, we pair apartment clearance with our <a href=\"/services/end-of-tenancy-clearance/\">end of tenancy clearance</a> service, with waste transfer paperwork for your records."]),
],
"meta": "Flat and apartment clearance across Liverpool, Chester, the Wirral & North Wales. Upper floors, communal access and parking all handled. Free quotes.",
"h1": "Flat & Apartment Clearance",
"lead": "Upper floors, narrow staircases, communal entrances and permit parking — flats are our everyday work.",
"intro": [
"Clearing a flat brings challenges a house does not: stairs or small lifts, communal hallways that must be protected and left spotless, managing agents with rules about timings, and city parking that needs planning. HouseClear handles flat and apartment clearances every week, from Liverpool city centre blocks to converted terraces in Chester.",
"We plan access before we arrive — checking parking, lift dimensions and any building requirements with you or the managing agent — so the clearance runs smoothly and neighbours are barely aware it is happening.",
"Whether it is an end of tenancy, a probate clearance, or a landlord turning a flat around between tenants, we clear the property completely, protect communal areas as we work, and leave both the flat and the hallway clean behind us."
],
"includes": [
"Upper-floor flats, maisonettes and apartments — with or without lifts",
"Communal hallways protected and left clean",
"Liaison with managing agents, concierges and building managers",
"City-centre parking and loading restrictions planned in advance",
"Furniture dismantled where staircases demand it",
"Full compliance paperwork for landlords and agents"
],
"faqs": [
("Do you charge extra for stairs?", "Access is factored into your quote up front, so there are no surprises on the day. A third-floor flat with no lift takes longer than a ground-floor one, and we simply price that honestly from the start."),
("Can you deal with the building's managing agent?", "Yes. If the block requires booking a service lift, providing insurance details or working set hours, we will handle that directly with the agent or concierge — just put us in touch."),
("What about parking in city centres?", "We plan it before we arrive. Where loading bays or permits are needed — common in central Liverpool and Chester — we arrange them, and any unavoidable costs are shown clearly in your quote rather than added later."),
("Can large furniture come out of a small flat?", "Almost always. Sofas, beds and wardrobes that went in can come out, and where they genuinely cannot, we dismantle them. It is a routine part of flat clearances for our team."),
("Do you clear flats for landlords between tenancies?", "Frequently. We clear abandoned belongings, remove old furniture, and provide the waste transfer note landlords need for their records. Most are booked within 2 to 3 days, and urgent ones can often be attended within 24 to 48 hours.")
],
"related": ["end-of-tenancy-clearance", "house-clearance", "partial-house-clearance", "full-house-clearance"],
},
{
"slug": "end-of-tenancy-clearance",
"sections": [
("If the tenant has left belongings behind", [
"Items a tenant leaves behind still belong to the tenant, so notice normally has to be given before anything is cleared. Our guide explains <a href=\"/guides/tenant-left-belongings-behind-landlord-guide/\">how long a landlord must keep a tenant's belongings</a> in England and Wales. For rentals near our base, see <a href=\"/house-clearance-wrexham/\">house clearance in Wrexham</a>, <a href=\"/house-clearance-chester/\">Chester</a> and <a href=\"/house-clearance-flintshire/\">Flintshire</a>."]),
],
"name": "End of Tenancy Clearance",
"nav": "End of Tenancy",
"title": "End of Tenancy Clearance Cheshire & N. Wales | HouseClear",
"meta": "End of tenancy clearance for landlords and agents across Chester, Cheshire, North Wales & Merseyside. Fast turnarounds, full waste paperwork.",
"h1": "End of Tenancy Clearance",
"lead": "Fast turnarounds for landlords, letting agents and tenants — with the waste paperwork your records need.",
"intro": [
"Every void day costs a landlord money. When a tenancy ends and the property is left full — abandoned furniture, bagged rubbish, a garage of belongings — HouseClear clears it quickly so cleaning, maintenance and reletting can start on schedule.",
"We work for private landlords, letting agents and housing providers across Cheshire, Merseyside and North Wales, and we understand what they need: reliable booking, honest fixed quotes from photos, tidy work, and a digital waste transfer note for the file. Tenants moving out also use us to clear unwanted items before check-out and protect their deposit.",
"End of tenancy clearances can usually be booked within 2 to 3 days of accepting the quote, and urgent voids can often be attended within 24 to 48 hours. Keys can be collected from and returned to your agent, so nobody has to meet us on site."
],
"includes": [
"Abandoned furniture, belongings and rubbish removed",
"Fixed quotes from agent or tenant photos — no site visit needed",
"Key collection and return via your letting agent",
"Gardens, garages and outbuildings included on request",
"Digital waste transfer notes for landlord records",
"Priority bookings to protect relet dates"
],
"faqs": [
("How quickly can you turn a property around?", "Usually within 2 to 3 days of accepting the quote, and urgent voids can often be attended within 24 to 48 hours. Most properties are cleared in a single day. Tell us your relet or inspection date and we will work to it."),
("Can you quote from photos without visiting?", "Yes — most of our landlord and agent work is quoted from photos or a video walkthrough. The quote is fixed, so what we agree is what you pay."),
("What paperwork do landlords receive?", "A digital waste transfer note, which landlords should keep for two years, plus a VAT invoice. If your agent needs our waste carrier licences and insurance certificates for their approved contractor list, we will happily supply them."),
("What about items the tenant left behind?", "We clear abandoned belongings as instructed, but responsibility for following the correct legal process on abandoned goods sits with the landlord or agent — most have a standard procedure, and we simply recommend confirming that step has been completed before booking."),
("Do you offer accounts for agents with regular work?", "Yes. Letting agents with regular clearances can arrange monthly invoicing and a single point of contact, which keeps bookings quick and paperwork simple.")
],
"related": ["flat-clearance", "full-house-clearance", "house-clearance", "partial-house-clearance"],
},
])
