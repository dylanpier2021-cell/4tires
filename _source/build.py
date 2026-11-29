#!/usr/bin/env python3
"""Static site generator for 4 Big Tires (4bigtire.com). Output: ./site"""
import json, os, shutil, html
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
DOMAIN = "https://www.4bigtire.com"
BIZ = dict(
    name="4 Big Tires", phone="(217) 552-1558", tel="+12175521558", email="4bigtires.il@gmail.com",
    street="1306 N Prospect Ave", city="Champaign", state="IL", zip="61820",
    lat=40.12900424096624, lng=-88.25748402678617,
    maps="https://www.google.com/maps/dir/?api=1&destination=4+Big+Tires+1306+N+Prospect+Ave+Champaign+IL",
    fb="https://www.facebook.com/A4bigtires/", nextdoor="https://nextdoor.com/pages/4-big-tires-champaign-il/",
    yelp="https://www.yelp.com/biz/4-big-tires-champaign-2",
    rating="4.6", reviews="670+",
)
E = html.escape

# ---------------------------------------------------------------- icons
IC = {
 "tire": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/><path d="M12 3v5M12 16v5M3 12h5M16 12h5"/></svg>',
 "used": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8M21 3v5h-5M21 12a9 9 0 0 1-15.5 6.2L3 16M3 21v-5h5"/></svg>',
 "patch": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="8" width="18" height="8" rx="4" transform="rotate(-45 12 12)"/><path d="M10 10l4 4M12 9.5v.01M9.5 12v.01M14.5 12v.01M12 14.5v.01"/></svg>',
 "balance": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v18M5 21h14M7 7h10M4 14l3-7 3 7a3 3 0 0 1-6 0zM14 14l3-7 3 7a3 3 0 0 1-6 0z"/></svg>',
 "rotate": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="6" height="7" rx="2"/><rect x="15" y="3" width="6" height="7" rx="2"/><rect x="3" y="14" width="6" height="7" rx="2"/><rect x="15" y="14" width="6" height="7" rx="2"/><path d="M9 6.5h6M9 17.5h6"/></svg>',
 "tpms": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 18a8 8 0 1 1 14 0"/><path d="M12 8v5"/><circle cx="12" cy="16" r=".5" fill="currentColor"/><path d="M4 21h16"/></svg>',
 "brake": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3"/><path d="M5 7a9 9 0 0 1 5-3.7M19 17a9 9 0 0 1-5 3.7"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M13 2L4 14h7l-1 8 9-12h-7z"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg>',
 "msg": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
}

# ---------------------------------------------------------------- services
SERVICES = [
 dict(slug="used-tires", icon="used", name="Used Tires", short="Inspected used tires with real tread left — affordable, mounted & balanced.",
  title="Used Tires in Champaign, IL — Inspected, Affordable, Mounted & Balanced",
  desc="Quality inspected used tires in Champaign, IL at affordable prices, with mounting and balancing included. Fresh stock daily, walk-ins welcome. 4 Big Tires, 1306 N Prospect Ave.",
  h1="Used tires that still have <span class='hl'>miles</span> in them.",
  lead="Every used tire on our rack is hand-inspected for tread depth, sidewall damage, age and repairs before it's sold. Prices are affordable — and they include mounting and balancing.",
  price="Call or text for price", time="~20 min",
  body=[
   ("h2","Big savings, no gamble"),
   ("p","A good used tire is one of the smartest ways to keep a car safe without paying new-tire prices. The trick is knowing which used tires are worth buying — and that's what we've been doing in Champaign since 2014. We don't sell bald tires, plugged sidewalls, or tires that are dry-rotted. If we wouldn't put it on our own car, it doesn't go on the rack."),
   ("h3","Every used tire is checked for"),
   ("ul",["Tread depth — measured with a gauge, not eyeballed","Sidewall cuts, bubbles, bulges and cracking","Previous repairs (no sidewall or shoulder repairs, ever)","DOT date code, so you know how old the rubber is","Even wear across the tread and an intact bead"]),
   ("gauge",None),
   ("h2","What's included"),
   ("p","Our used tire price includes mounting on your wheel and computer balancing. Need a new valve stem or TPMS service? We'll tell you before we do it — no surprise add-ons at the register."),
   ("callout","Stock changes every day. Text or call us your tire size (it's on your sidewall, like 225/65R17) and we'll tell you what's on the rack and hold a set for you."),
   ("h2","Pairs, sets, and singles"),
   ("p","Need just one to match the other three? We'll do our best to match brand and tread depth so your car drives even. For all-wheel-drive vehicles we'll talk you through tread-matching, since a big difference between tires can stress the drivetrain."),
  ],
  faq=[("How much are used tires at 4 Big Tires?","Used tire prices depend on size and tread, and include mounting and balancing. Call or text your size to (217) 552-1558 for an exact price."),
       ("Are used tires safe?","A properly inspected used tire with good tread, no sidewall damage and no unsafe repairs is safe for daily driving. We check every tire before it goes on the rack and won't sell tires we wouldn't run ourselves."),
       ("Can you hold a used tire for me?","Yes. Call (217) 552-1558 or text us your size and we'll hold a matching tire or set while you head over."),
       ("Do I need an appointment?","No. We're walk-in, first-come first-served, open every day.")]),
 dict(slug="new-tires", icon="tire", name="New Tires", short="All major brands at fair prices — in stock or ordered same-day.",
  title="New Tires in Champaign, IL — All Major Brands, Fair Prices",
  desc="Buy new tires in Champaign, IL. All major brands and sizes, in stock or ordered same-day, installed while you wait. Honest advice, up-front pricing at 4 Big Tires.",
  h1="New tires, <span class='hl'>honest</span> prices.",
  lead="Passenger, SUV, light truck and performance sizes from the brands you know. If it's not on the shelf, we can usually get it same-day or next.",
  price="Call for quote", time="~30 min / set",
  body=[
   ("h2","The right tire for how you actually drive"),
   ("p","Central Illinois means snow, slush, summer heat and a lot of highway miles on I-74 and I-57. We'll ask how you drive, how long you plan to keep the car, and what you want to spend — then give you two or three good options, not a sales pitch."),
   ("ul",["All-season tires for daily commuters","All-terrain and highway tires for trucks and SUVs","Winter and all-weather tires","Budget, mid-range and premium options for every size"]),
   ("h2","Installed while you wait"),
   ("p","Every new tire set includes professional mounting and computer balancing. We'll check your valve stems and TPMS sensors, set pressures to your door-jamb spec, and torque your lug nuts to the right number."),
   ("callout","Not sure if you need new tires yet? Ask us. We'll measure your tread and give you a straight answer — even if it means telling you to wait."),
  ],
  faq=[("What tire brands do you carry?","We sell all major brands and can order most sizes same-day or next. Call (217) 552-1558 with your size for a quote."),
       ("Should I buy new or used?","If you're keeping the car a long time or drive lots of highway miles, new tires usually make sense. If you need a budget fix or a single replacement, a quality used tire can save you a lot. We'll explain both."),
       ("How long does installation take?","Most four-tire installs take about 30 minutes once your car is in the bay.")]),
 dict(slug="flat-tire-repair", icon="patch", name="Flat Tire Repair", short="Patched right, not just plugged. Done while you wait.",
  title="Flat Tire Repair in Champaign, IL — Patch & Plug While You Wait",
  desc="Fast flat tire repair in Champaign, IL. Nail, screw or slow leak? We patch and plug tires the right way while you wait. Walk-ins welcome at 4 Big Tires.",
  h1="Nail in your tire? We'll have you <span class='hl'>rolling</span> fast.",
  lead="Screws, nails, slow leaks and bead leaks — we find the problem, repair it properly from the inside, and get you back on the road, usually in about 15–20 minutes.",
  price="Low flat rate", time="~15–20 min",
  body=[
   ("h2","Patch & plug — the right way"),
   ("p","A quick roadside plug from the outside is a temporary fix. We dismount the tire, inspect the inside for damage, and install a combination patch-plug that seals the inner liner and fills the puncture channel. Then we remount, balance and check pressure."),
   ("h3","When a tire can be repaired"),
   ("ul",["The puncture is in the tread area — not the sidewall or shoulder","The hole is 1/4\" (6 mm) or smaller","The tire hasn't been driven on flat long enough to damage the inner wall","There's enough tread left to be worth saving"]),
   ("callout","If your tire can't be safely repaired, we'll show you why — and we usually have a used replacement in stock so you're not stuck."),
   ("h2","Slow leaks we track down"),
   ("p","Not every flat is a nail. Corroded wheel beads, leaking valve stems and bent rims all cause slow leaks. We dunk-test and find the actual source so you're not back next week."),
  ],
  faq=[("How much does a flat repair cost?","Flat repairs are a low flat rate. Call (217) 552-1558 for current pricing."),
       ("Can you fix a tire with a nail in the sidewall?","No — sidewall and shoulder punctures can't be safely repaired. We'll replace the tire, often with a matching used tire to keep cost down."),
       ("How long does a flat repair take?","Most repairs take about 15–20 minutes. No appointment needed.")]),
 dict(slug="mounting-balancing", icon="balance", name="Mounting & Balancing", short="Precision computer balancing for a smooth, vibration-free ride.",
  title="Tire Mounting & Balancing in Champaign, IL",
  desc="Tire mounting and computer wheel balancing in Champaign, IL. Bought tires online? We'll install them. Fix highway vibration fast at 4 Big Tires.",
  h1="Smooth at <span class='hl'>70 mph</span>. Every time.",
  lead="A shaking steering wheel on the interstate is almost always balance. We mount tires without scratching your wheels and computer-balance them to spec.",
  price="Per tire", time="~20–30 min",
  body=[
   ("h2","Mounting that respects your wheels"),
   ("p","We use modern tire machines and take care with alloy and low-profile wheels. New valve stems are available, and we'll check TPMS sensors while the tire is off."),
   ("h2","Computer balancing"),
   ("p","Tires and wheels are never perfectly uniform. Our computer balancer spins each assembly and tells us exactly where to place weights so the wheel spins true — removing that 55–75 mph shimmy."),
   ("h3","Signs you need a balance"),
   ("ul",["Steering wheel vibration at highway speed","Seat or floor vibration","Cupped or scalloped tread wear","You just had tires mounted or repaired"]),
   ("callout","Bought tires online or have a set in your garage? Bring them in — we'll mount and balance them."),
  ],
  faq=[("Do you install tires I bought somewhere else?","Yes. Bring them in and we'll mount and balance them."),
       ("How often should tires be balanced?","Any time a tire is mounted or repaired, and whenever you feel vibration at highway speeds.")]),
 dict(slug="tire-rotation", icon="rotate", name="Tire Rotation", short="Even wear, longer tire life. Quick in-and-out service.",
  title="Tire Rotation in Champaign, IL — Make Your Tires Last Longer",
  desc="Tire rotation in Champaign, IL. Even out tread wear and get more miles from your tires. Quick walk-in service at 4 Big Tires on N Prospect Ave.",
  h1="Get every <span class='hl'>mile</span> you paid for.",
  lead="Front tires wear faster than rears. Rotating them on schedule evens out wear so your whole set lasts longer — and drives better while it does.",
  price="Quick service", time="~15 min",
  body=[
   ("h2","Why rotate?"),
   ("p","Steering and braking forces wear front tires faster, especially on front-wheel-drive cars. Moving tires to new positions every 5,000–7,500 miles keeps wear even, keeps handling predictable, and helps protect tire warranties."),
   ("ul",["Recommended every 5,000–7,500 miles (or every oil change)","Pressures checked and set to your door-jamb spec","Quick tread and damage check on every tire","Lug nuts torqued to spec"]),
   ("callout","While your car's up, we'll tell you how much tread you have left — honestly."),
  ],
  faq=[("How often should I rotate my tires?","Every 5,000–7,500 miles for most vehicles, or follow your owner's manual."),
       ("Do I need an appointment for a rotation?","No — walk in any day we're open.")]),
 dict(slug="tpms-service", icon="tpms", name="TPMS Sensor Service", short="Reset, replace and program tire pressure sensors.",
  title="TPMS Sensor Service in Champaign, IL — Tire Pressure Light On?",
  desc="Tire pressure light on? TPMS sensor reset, replacement and programming in Champaign, IL. Fast diagnosis at 4 Big Tires, 1306 N Prospect Ave.",
  h1="Tire pressure light <span class='hl'>on?</span>",
  lead="Sometimes it's just low air. Sometimes it's a dead sensor battery or a damaged valve. We figure out which and fix it — reset, replace or program.",
  price="Diagnosis first", time="~20 min",
  body=[
   ("h2","What your TPMS light means"),
   ("p","A solid light usually means one or more tires are low — common when Champaign temperatures drop. A flashing light that then stays on usually means a sensor problem. Either way, we'll check every tire and scan the sensors."),
   ("ul",["Pressure check and fill on all tires","Sensor scan to find dead or damaged sensors","Sensor replacement and programming to your vehicle","Relearn/reset so the light stays off"]),
   ("callout","Cold snaps drop tire pressure about 1 PSI for every 10°F. If your light came on the first cold morning of the year, swing by — it may just need air."),
  ],
  faq=[("Why is my tire pressure light on after I filled my tires?","Some vehicles need a relearn procedure, or a sensor may have a dead battery. We can scan and fix it."),
       ("Do I need new TPMS sensors with new tires?","Not always. Sensors usually last 7–10 years. We'll test yours and only replace what's actually failing.")]),
 dict(slug="brake-service", icon="brake", name="Brake Service", short="Pads, rotors and brake inspections at fair prices.",
  title="Brake Repair in Champaign, IL — Pads, Rotors & Inspections",
  desc="Brake service in Champaign, IL: brake pads, rotors and inspections at honest prices. Grinding or squealing brakes? Stop by 4 Big Tires.",
  h1="Brakes that <span class='hl'>stop</span> like they should.",
  lead="Squealing, grinding, or a soft pedal? We inspect your brakes, show you what we find, and quote it straight — pads, rotors and hardware.",
  price="Free quote", time="Same day",
  body=[
   ("h2","Brake warning signs"),
   ("ul",["High-pitched squeal when braking (wear indicators)","Grinding or scraping — metal-on-metal, get it checked now","Steering wheel or pedal pulses when stopping","Car pulls to one side when braking","Pedal feels soft or goes further to the floor"]),
   ("h2","What we do"),
   ("p","We pull the wheels, measure pad thickness and rotor condition, and look for leaks or stuck hardware. You'll get a clear quote before any work starts. Front pads, rear pads, rotors — done right, and usually the same day."),
   ("callout","Since your wheels are already off, it's a great time to check your tires too. We'll let you know what we see on both."),
  ],
  faq=[("How do I know if I need new brakes?","Squealing, grinding, pulsing or a soft pedal are all signs. We'll inspect and show you the pads and rotors."),
       ("Do you replace rotors?","Yes. We replace pads and rotors and will tell you honestly if your rotors can stay.")]),
 dict(slug="same-day-tire-service", icon="bolt", name="Same-Day & Walk-In Service", short="No appointment needed. Most jobs in & out in about 20 minutes.",
  title="Same-Day Walk-In Tire Service in Champaign, IL — Open 7 Days",
  desc="Need tires today? Walk-in tire service in Champaign, IL, open 7 days. Most jobs in and out in about 20 minutes. Just off I-74 on Prospect Ave.",
  h1="Need tires <span class='hl'>today?</span> Come now.",
  lead="No appointments, no waiting until next week. We're open seven days, first-come first-served, and most tire jobs are done in about 20 minutes.",
  price="Walk-in", time="Most jobs ~20 min",
  body=[
   ("h2","Built for real life"),
   ("p","Flats don't make appointments. Neither do we. Whether you picked up a screw on the way to work, got a low-pressure alert on I-74, or just found out you're down to the cords, pull in and we'll get you moving."),
   ("ul",["Open Mon–Sat 9 AM–7 PM, Sun 10 AM–4 PM","Walk-ins welcome, first-come first-served","Clean, comfortable waiting area","Just minutes from the I-74 Prospect Ave exit"]),
   ("callout","Traveling through? Call ahead at (217) 552-1558 — we'll tell you if we have your size before you get off the highway."),
  ],
  faq=[("Are you open on Sundays?","Yes, Sunday 10 AM–4 PM. Monday–Saturday 9 AM–7 PM."),
       ("How long will I wait?","Most tire jobs take about 20 minutes once you're in the bay. Saturdays can be busier — call ahead and we'll tell you how it looks.")]),
]

# ---------------------------------------------------------------- service areas
AREAS = [
 dict(slug="champaign", name="Champaign", county="Champaign County", miles="0", route="We're right here on North Prospect Avenue, just south of I-74.",
  intro="We're Champaign's locally owned tire shop — family-run on North Prospect since 2014. From Campustown to Cherry Hills, from Parkland College to the Market Place area, Champaign drivers come to us for honest used and new tires and fast flat repairs.",
  near=["Campustown & UIUC","Downtown Champaign","Parkland College area","Market Place / North Prospect","Cherry Hills & Southwest Champaign","Garden Hills"],
  note="Students: bring your size or just pull in — we deal with a lot of first-time tire buyers and we'll explain everything plainly."),
 dict(slug="urbana", name="Urbana", county="Champaign County", miles="about 3", route="Take University Ave or Bradley Ave west into Champaign, then head north on Prospect Ave.",
  intro="Urbana drivers are a few minutes from our shop. Whether you're near Carle, the east side of campus, or out by Cunningham Ave, we're a quick drive for used tires, new tires and same-day flat repair.",
  near=["Downtown Urbana","East campus","Carle area","Cunningham Ave corridor","Meadowbrook & South Urbana"],
  note="Many of our regulars drive over from Urbana — and they keep coming back for the honest pricing."),
 dict(slug="savoy", name="Savoy", county="Champaign County", miles="about 7", route="Head north on US-45 (Dunlap Ave / Neil St) into Champaign, then west to Prospect Ave.",
  intro="Savoy families and commuters choose 4 Big Tires for fair prices and no-pressure advice. It's a short drive up US-45 to our shop on North Prospect.",
  near=["Prairie Fields","US-45 / Dunlap corridor","Willard Airport area","Curtis Rd area"],
  note="Coming from Willard Airport with a low tire? Call us — we'll check it the same day."),
 dict(slug="mahomet", name="Mahomet", county="Champaign County", miles="about 10", route="Take I-74 east to Exit 181 (Prospect Ave), then head south on Prospect.",
  intro="Mahomet is a straight shot down I-74 to our shop. Commuters from Mahomet use us for used tires, highway-ready new tires, and balancing that gets rid of that interstate vibration.",
  near=["Lake of the Woods","Downtown Mahomet","Thornewood & Ridge areas","I-74 commuters"],
  note="On the I-74 commute every day? Ask us about tires rated for high-mileage highway driving."),
 dict(slug="rantoul", name="Rantoul", county="Champaign County", miles="about 17", route="Take I-57 south, then I-74 east to Exit 181 (Prospect Ave), and head south.",
  intro="Rantoul drivers make the trip down I-57 for our used tire prices and same-day service. Text us your size first and we'll tell you what's in stock before you drive.",
  near=["Downtown Rantoul","Former Chanute area","US-45 corridor","I-57 commuters"],
  note="Save the drive: text your tire size to (217) 552-1558 and we'll confirm stock and hold your set."),
 dict(slug="st-joseph", name="St. Joseph", county="Champaign County", miles="about 12", route="Take I-74 west to Exit 181 (Prospect Ave), then head south on Prospect.",
  intro="St. Joseph is just down I-74 from our shop. Families out east choose us for straight answers, fair used tire prices and quick flat repairs.",
  near=["Downtown St. Joseph","I-74 corridor","Ogden & surrounding farms"],
  note="Farm trucks and family SUVs welcome — ask about light truck sizes."),
 dict(slug="tolono", name="Tolono", county="Champaign County", miles="about 12", route="Head north on US-45 through Savoy into Champaign, then west to Prospect Ave.",
  intro="Tolono drivers head up US-45 to us for tires and repairs at prices that make the drive worth it.",
  near=["Downtown Tolono","US-45 corridor","Sadorus & Philo area"],
  note="Call ahead and we'll have your size ready when you pull in."),
 dict(slug="thomasboro", name="Thomasboro", county="Champaign County", miles="about 11", route="Take US-45 south into Urbana, or I-57 south to I-74 east and Exit 181 (Prospect Ave).",
  intro="Thomasboro neighbors know us for treating people right. It's a short drive south for used tires, new tires and repairs.",
  near=["Thomasboro","US-45 north corridor","Rural Champaign County"],
  note="Neighbors from Thomasboro have recommended us on Nextdoor — we appreciate it."),
 dict(slug="monticello", name="Monticello", county="Piatt County", miles="about 25", route="Take I-72 east into Champaign, then head north to Prospect Ave.",
  intro="Monticello and Piatt County drivers make the run east on I-72 for our used-tire prices. A quick call first means no wasted trip.",
  near=["Downtown Monticello","I-72 corridor","White Heath & Piatt County"],
  note="Worth the drive for a full set — text us your size and we'll quote the whole job."),
 dict(slug="fisher", name="Fisher", county="Champaign County", miles="about 20", route="Take I-57 south, then I-74 east to Exit 181 (Prospect Ave), and head south.",
  intro="Fisher and northwest Champaign County drivers rely on us for affordable used tires and honest service without the dealership price tag.",
  near=["Fisher","Dewey & Foosland","Northwest Champaign County"],
  note="Call (217) 552-1558 before you head out — we'll check stock for your size."),
 dict(slug="i-74-travelers", name="I-74 & I-57 Travelers", county="Passing through Champaign", miles="minutes", route="From I-74, take Exit 181 (Prospect Ave) and head south. From I-57, take I-74 east to Exit 181.",
  intro="Got a low-tire alert or a flat on I-74 or I-57? We're one of the closest walk-in tire shops to the Prospect Ave exit, open seven days. Travelers from all over the Midwest have pulled in and been back on the road fast.",
  near=["I-74 Exit 181 — Prospect Ave","I-57 / I-74 interchange","I-72 into Champaign","Hotels on North Prospect"],
  note="Call (217) 552-1558 from the road — tell us your size and we'll be ready when you pull in."),
]

# ---------------------------------------------------------------- reviews (real, from public review sites)
REVIEWS = [
 ("They are quick and best prices! The guy who runs the place is super nice! I tell everyone to go there first!","Gabrielle M.","Google"),
 ("I love coming here to get tires. The customer service is awesome, I'm treated with respect every time I come here. The owner is awesome!!","K. T., Urbana","Nextdoor"),
 ("Great work. Fast. Great price. Hard workers. 4 Big Tires are the best.","Derrick W.","Yelp"),
 ("Great Service, Great People, Great Pricing.","Brandi C.","Google"),
 ("Very nice place for tire problems. Professional. Affordable and fast, highly recommended!","Miami L.","Yelp"),
 ("Another good experience with them yesterday — gave us an honest assessment of the tire situation.","Verified customer","Yelp"),
 ("Hands down one of the best auto shops I've been to. The quality of their work is outstanding.","Verified customer","Google"),
 ("Amazing people.","M. R., Thomasboro","Nextdoor"),
]

FAQ_GENERAL = [
 ("Do I need an appointment?","No. We're walk-in only, first-come first-served, seven days a week. Calling ahead helps if you want us to check stock for your size."),
 ("What are your hours?","Monday through Saturday 9 AM–7 PM, Sunday 10 AM–4 PM."),
 ("How much do used tires cost?","Prices depend on your tire size and tread depth, and include mounting and balancing. Call or text your size for an exact price."),
 ("Where are you located?","1306 N Prospect Ave, Champaign, IL 61820 — just south of the I-74 Prospect Ave exit (Exit 181)."),
 ("Do you sell new tires too?","Yes. We carry and order all major brands, and most sizes are available same-day or next."),
 ("How long does a flat repair take?","Usually about 15–20 minutes once your car is in the bay."),
 ("Can you install tires I bought online?","Yes — bring them in for mounting and balancing."),
 ("Do you do brakes?","Yes. We inspect and replace brake pads and rotors, and quote everything before we start."),
 ("How do I find my tire size?","Look on the sidewall for a code like 225/65R17. Use the tire size decoder on our homepage, or just text us a photo of your sidewall."),
 ("Is there a waiting area?","Yes — a clean, newly remodeled lobby with seating."),
]

HOURS = [("Monday",1,"9:00 AM – 7:00 PM"),("Tuesday",2,"9:00 AM – 7:00 PM"),("Wednesday",3,"9:00 AM – 7:00 PM"),("Thursday",4,"9:00 AM – 7:00 PM"),("Friday",5,"9:00 AM – 7:00 PM"),("Saturday",6,"9:00 AM – 7:00 PM"),("Sunday",0,"10:00 AM – 4:00 PM")]

# ---------------------------------------------------------------- schema
def biz_schema():
    return {
      "@context":"https://schema.org","@type":["TireShop","AutoRepair"],"@id":DOMAIN+"/#business",
      "name":BIZ["name"],"url":DOMAIN+"/","telephone":BIZ["tel"],"email":BIZ["email"],
      "image":[DOMAIN+"/img/shop-night.jpg",DOMAIN+"/img/lobby.jpg"],"logo":DOMAIN+"/img/logo.jpg",
      "priceRange":"$","foundingDate":"2014",
      "description":"Family-owned tire shop in Champaign, IL since 2014. New and used tires, flat repair, mounting, balancing, rotation, TPMS and brake service. Walk-ins welcome.",
      "address":{"@type":"PostalAddress","streetAddress":BIZ["street"],"addressLocality":BIZ["city"],"addressRegion":BIZ["state"],"postalCode":BIZ["zip"],"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":BIZ["lat"],"longitude":BIZ["lng"]},
      "openingHoursSpecification":[
        {"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"09:00","closes":"19:00"},
        {"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"10:00","closes":"16:00"}],
      "areaServed":[{"@type":"City","name":a["name"]} for a in AREAS if a["slug"]!="i-74-travelers"],
      "sameAs":[BIZ["fb"],BIZ["nextdoor"],BIZ["yelp"]],
      "hasOfferCatalog":{"@type":"OfferCatalog","name":"Tire services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"]}} for s in SERVICES]},
    }

def crumbs_schema(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":DOMAIN+u} for i,(n,u) in enumerate(items)]}

def faq_schema(qs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]}

# ---------------------------------------------------------------- layout
def page(path, title, desc, body, depth, active="", schemas=(), canonical=None, og_img="img/og.jpg"):
    p = "../"*depth
    canonical = canonical or (DOMAIN + "/" + path.replace("index.html","").replace(".html",""))
    if canonical.endswith("/") and canonical != DOMAIN+"/": canonical = canonical[:-1]
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s,separators=(",",":"))}</script>' for s in [biz_schema(),*schemas])
    def cur(k): return ' aria-current="page"' if active==k else ""
    svc_links = "".join(f'<a href="{p}services/{s["slug"]}.html">{E(s["name"])}<span>→</span></a>' for s in SERVICES)
    area_links = "".join(f'<a href="{p}areas/{a["slug"]}.html">{E(a["name"])}<span>{"home" if a["slug"]=="champaign" else a["miles"]+" mi"}</span></a>' for a in AREAS if a["slug"]!="i-74-travelers")
    mob_svc = "".join(f'<a href="{p}services/{s["slug"]}.html">{E(s["name"])}</a>' for s in SERVICES)
    mob_area = "".join(f'<a href="{p}areas/{a["slug"]}.html">{E(a["name"])}</a>' for a in AREAS)
    foot_svc = "".join(f'<li><a href="{p}services/{s["slug"]}.html">{E(s["name"])}</a></li>' for s in SERVICES)
    foot_area = "".join(f'<li><a href="{p}areas/{a["slug"]}.html">{E(a["name"]) if a["slug"]=="i-74-travelers" else "Tires in "+E(a["name"])}</a></li>' for a in AREAS)
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canonical}">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="4 Big Tires">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:image" content="{DOMAIN}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0e10">
<link rel="icon" href="{p}img/apple-touch-icon.png"><link rel="apple-touch-icon" href="{p}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&family=Montserrat:wght@800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">
{sch}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap">
  <div class="status" data-status><i></i><span>Open 7 days</span></div>
  <div><span class="hide-sm">{BIZ['street']}, Champaign · </span><a href="tel:{BIZ['tel']}">{BIZ['phone']}</a></div>
</div></div>
<header class="nav"><div class="wrap">
  <a class="logo" href="{p}index.html" aria-label="4 Big Tires home"><span class="word">4 Big Tires<i></i></span></a>
  <ul class="menu">
    <li><a href="{p}services.html"{cur('services')}>Services</a><div class="drop">{svc_links}</div></li>
    <li><a href="{p}services/used-tires.html"{cur('used')}>Used Tires</a></li>
    <li><a href="{p}areas.html"{cur('areas')}>Areas</a><div class="drop cols">{area_links}</div></li>
    <li><a href="{p}reviews.html"{cur('reviews')}>Reviews</a></li>
    <li><a href="{p}about.html"{cur('about')}>About</a></li>
    <li><a href="{p}faq.html"{cur('faq')}>FAQ</a></li>
    <li><a href="{p}contact.html"{cur('contact')}>Contact</a></li>
  </ul>
  <div class="nav-cta">
    <a class="btn btn-o" href="{p}index.html#decoder">Find my size</a>
    <a class="btn btn-y" href="tel:{BIZ['tel']}">{IC['phone']}<span>{BIZ['phone']}</span></a>
    <button class="burger" data-menu aria-label="Open menu" aria-expanded="false" aria-controls="mobile"><span></span></button>
  </div>
</div></header>
<nav class="mobile" id="mobile" aria-label="Mobile">
  <button class="close" data-menu aria-label="Close menu">×</button>
  <a href="{p}index.html">Home</a>
  <a href="{p}services.html">Services</a><div class="sub">{mob_svc}</div>
  <a href="{p}areas.html">Areas we serve</a><div class="sub">{mob_area}</div>
  <a href="{p}reviews.html">Reviews</a><a href="{p}about.html">About</a><a href="{p}faq.html">FAQ</a><a href="{p}contact.html">Contact</a>
</nav>
<main id="main">
{body}
</main>
<footer><div class="wrap">
  <div class="foot-grid">
    <div>
      <a class="logo" href="{p}index.html"><span class="word">4 Big Tires<i></i></span></a>
      <p style="color:#aeb2b8;margin:18px 0 20px;max-width:34ch">Family-owned tire shop serving Champaign–Urbana since 2014. Honest, fast, affordable.</p>
      <div class="info-list">
        <a href="{BIZ['maps']}" target="_blank" rel="noopener">{IC['pin']}<span>{BIZ['street']}<br>Champaign, IL {BIZ['zip']}</span></a>
        <a href="tel:{BIZ['tel']}">{IC['phone']}<span>{BIZ['phone']}</span></a>
        <a href="mailto:{BIZ['email']}">{IC['mail']}<span>{BIZ['email']}</span></a>
        <div>{IC['clock']}<span>Mon–Sat 9–7 · Sun 10–4</span></div>
      </div>
    </div>
    <div><h4>Services</h4><ul>{foot_svc}</ul></div>
    <div><h4>Areas</h4><ul>{foot_area}</ul></div>
    <div><h4>Company</h4><ul>
      <li><a href="{p}about.html">About us</a></li><li><a href="{p}reviews.html">Reviews</a></li><li><a href="{p}faq.html">FAQ</a></li><li><a href="{p}contact.html">Contact</a></li><li><a href="{p}sitemap.html">Sitemap</a></li>
      <li><a href="{BIZ['fb']}" target="_blank" rel="noopener">Facebook</a></li><li><a href="{BIZ['nextdoor']}" target="_blank" rel="noopener">Nextdoor</a></li><li><a href="{BIZ['yelp']}" target="_blank" rel="noopener">Yelp</a></li>
    </ul></div>
  </div>
  <div class="foot-big" aria-hidden="true">4 Big Tires</div>
  <div class="foot-bottom"><span>© <span data-year>{date.today().year}</span> 4 Big Tires · Champaign, IL · All rights reserved</span><span>Website by Pierson Digital Marketing</span></div>
</div></footer>
<div class="mbar"><a class="btn btn-y" href="tel:{BIZ['tel']}">{IC['phone']}Call now</a><a class="btn btn-o" href="{BIZ['maps']}" target="_blank" rel="noopener">{IC['pin']}Directions</a></div>
<script src="{p}assets/app.js" defer></script>
</body></html>"""

# ---------------------------------------------------------------- blocks
def crumbs_html(items, p):
    out=[]
    for i,(n,u) in enumerate(items):
        if i==len(items)-1: out.append(f'<span aria-current="page">{E(n)}</span>')
        else: out.append(f'<a href="{p}{u.lstrip("/") or "index.html"}">{E(n)}</a><span aria-hidden="true">/</span>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(out)}</nav>'

def svc_cards(p, feature=True):
    cards=[]
    for i,s in enumerate(SERVICES):
        if feature and s["slug"]=="used-tires":
            cards.append(f'<a class="svc feature rv" href="{p}services/{s["slug"]}.html"><span class="num">0{i+1} / Most popular</span><div class="big">Used</div><h3>Tires, mounted &amp; balanced</h3><p>Hand-inspected used tires with plenty of tread. New stock every day — text us your size and we\'ll hold a set.</p><span class="go">Shop used tires</span></a>')
        else:
            wide = " wide" if (feature and s["slug"]=="same-day-tire-service") else ""
            if wide:
                cards.append(f'<a class="svc wide rv" href="{p}services/{s["slug"]}.html"><div class="ico">{IC[s["icon"]]}</div><h3>{E(s["name"])}</h3><p>{E(s["short"])} Open 7 days — Mon–Sat 9–7, Sun 10–4.</p><span class="go">Learn more</span></a>'); continue
            cards.append(f'<a class="svc rv" href="{p}services/{s["slug"]}.html"><span class="num">0{i+1}</span><div class="ico">{IC[s["icon"]]}</div><h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="go">Learn more</span></a>')
    return f'<div class="svc-grid">{"".join(cards)}</div>'

def reviews_block(p, n=6, head=True):
    revs="".join(f'<div class="rev rv"><div class="stars" aria-label="5 stars">★★★★★</div><q>{E(t)}</q><div class="who"><b>{E(w)}</b><span>via {E(s)}</span></div></div>' for t,w,s in REVIEWS[:n])
    return f'''<section class="sec"><div class="wrap rev-wrap">
  <div class="score rv"><span class="eyebrow">Reviews</span><div class="big">{BIZ['rating']}</div><div class="stars">★★★★★</div>
  <p>Average rating from <b style="color:#fff">{BIZ['reviews']} Google reviews</b>. The best advertising we've ever had is our customers.</p>
  <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:24px"><a class="btn btn-y" href="{p}reviews.html">Read reviews</a><a class="btn btn-o" href="https://search.google.com/local/writereview?placeid=ChIJhaan0VbXDIgRXUU8oOeWlFw" target="_blank" rel="noopener">Leave a review</a></div></div>
  <div class="revs">{revs}</div>
</div></section>'''

def visit_block(p):
    rows="".join(f'<tr data-day="{d}"><td>{n}</td><td>{h}</td></tr>' for n,d,h in HOURS)
    return f'''<section class="sec" id="visit"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Visit us</span><h2>Pull in. <span class="hl">We'll handle it.</span></h2></div><p>Walk-ins welcome, first-come first-served. Just south of the I-74 Prospect Ave exit.</p></div>
  <div class="visit">
    <div class="visit-card rv">
      <div class="status" data-status style="color:#fff"><i></i><span>Checking hours…</span></div>
      <table class="hours">{rows}</table>
      <div class="info-list">
        <a href="{BIZ['maps']}" target="_blank" rel="noopener">{IC['pin']}<span><b>{BIZ['street']}</b><br>Champaign, IL {BIZ['zip']}</span></a>
        <a href="tel:{BIZ['tel']}">{IC['phone']}<span><b>{BIZ['phone']}</b> — call or text</span></a>
      </div>
      <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:26px"><a class="btn btn-y" href="{BIZ['maps']}" target="_blank" rel="noopener">Get directions</a><a class="btn btn-o" href="tel:{BIZ['tel']}">Call the shop</a></div>
    </div>
    <div class="map rv"><iframe title="Map to 4 Big Tires" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=4%20Big%20Tires%2C%201306%20N%20Prospect%20Ave%2C%20Champaign%2C%20IL%2061820&z=15&output=embed"></iframe></div>
  </div>
</div></section>'''

def cta_block(p, h="Need tires <br>today?", sub="Walk in anytime we're open, or call ahead and we'll check stock for your size."):
    return f'''<section class="sec" style="padding-top:20px"><div class="wrap"><div class="cta-band rv">
  <div><h2>{h}</h2><p>{sub}</p></div>
  <div class="acts"><a class="phone" href="tel:{BIZ['tel']}">{BIZ['phone']}</a><div style="display:flex;gap:10px;flex-wrap:wrap"><a class="btn btn-d" href="tel:{BIZ['tel']}">Call now</a><a class="btn btn-d" href="{BIZ['maps']}" target="_blank" rel="noopener">Directions</a></div></div>
</div></div></section>'''

def faq_block(qs, light=False):
    items="".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in qs)
    return f'<div class="faq">{items}</div>'

DECODER = f'''<section class="sec" id="decoder"><div class="wrap">
  <div class="decoder rv">
    <div class="dec-left">
      <span class="eyebrow">Tire size decoder</span>
      <h2 style="margin-top:14px">What's on your <span class="hl">sidewall?</span></h2>
      <p class="lead" style="margin-top:16px">Type the size printed on your tire. We'll decode it, then you can text it straight to the shop to check new &amp; used stock.</p>
      <div class="size-input"><label for="size" class="sr" style="position:absolute;left:-9999px">Tire size</label><input id="size" value="225/65R17" autocomplete="off" spellcheck="false" inputmode="text" aria-describedby="decerr"></div>
      <div class="dec-err" id="decerr" role="status"></div>
      <div class="examples"><span style="font-size:13px;color:var(--mute);align-self:center;margin-right:4px">Popular:</span>
        <button data-ex="205/55R16">205/55R16</button><button data-ex="215/60R16">215/60R16</button><button data-ex="235/65R18">235/65R18</button><button data-ex="LT265/70R17">LT265/70R17</button><button data-ex="275/55R20">275/55R20</button></div>
    </div>
    <div class="dec-right" aria-live="polite">
      <div class="sidewall" id="sidewall"></div>
      <div class="dec-rows" id="decrows"></div>
      <div class="dec-cta"><a class="btn btn-y" id="dectext" href="sms:{BIZ['tel']}">{IC['msg']}Text this size to the shop</a><a class="btn btn-o" id="deccall" href="tel:{BIZ['tel']}">Call</a></div>
    </div>
  </div>
</div></section>'''

GAUGE = '''<div class="gauge">
 <div class="g good"><small>New</small><strong>10/32"</strong><div class="bar"><i style="width:100%;background:var(--ok)"></i></div><p>Typical new tire depth</p></div>
 <div class="g ok"><small>Good</small><strong>6/32"</strong><div class="bar"><i style="width:60%;background:#ffc21a"></i></div><p>Plenty of life left</p></div>
 <div class="g low"><small>Plan ahead</small><strong>4/32"</strong><div class="bar"><i style="width:40%;background:#ff9a3d"></i></div><p>Wet &amp; snow grip drops — start shopping</p></div>
 <div class="g bad"><small>Replace</small><strong>2/32"</strong><div class="bar"><i style="width:20%;background:var(--bad)"></i></div><p>Legal minimum — replace now</p></div>
</div>'''

def side_block(p, cur_slug=None, kind="svc"):
    svc = "".join(f'<li><a href="{p}services/{s["slug"]}.html"{" aria-current=page" if s["slug"]==cur_slug else ""}>{E(s["name"])}<span>→</span></a></li>' for s in SERVICES)
    return f'''<aside class="side">
  <div class="side-card y"><h4>Walk in today</h4><p>No appointment needed. Most jobs in &amp; out in about 20 minutes.</p><a class="phone" href="tel:{BIZ['tel']}">{BIZ['phone']}</a><a class="btn btn-d" style="width:100%;margin-top:12px" href="{BIZ['maps']}" target="_blank" rel="noopener">Get directions</a></div>
  <div class="side-card"><h4>Services</h4><ul>{svc}</ul></div>
  <div class="side-card"><div class="status" data-status style="margin-bottom:10px"><i></i><span>Open 7 days</span></div><p style="color:#aeb2b8;font-size:15px">Mon–Sat 9 AM–7 PM<br>Sunday 10 AM–4 PM<br><br>{BIZ['street']}<br>Champaign, IL {BIZ['zip']}</p></div>
</aside>'''

def render_body(parts):
    out=[]
    for kind,val in parts:
        if kind=="h2": out.append(f"<h2>{E(val)}</h2>")
        elif kind=="h3": out.append(f"<h3>{E(val)}</h3>")
        elif kind=="p": out.append(f"<p>{E(val)}</p>")
        elif kind=="ul": out.append('<ul class="check">'+"".join(f"<li>{E(x)}</li>" for x in val)+"</ul>")
        elif kind=="callout": out.append(f'<div class="callout"><p>{E(val)}</p></div>')
        elif kind=="gauge": out.append("<h3>Tread depth, explained</h3>"+GAUGE)
    return "".join(out)

# ---------------------------------------------------------------- pages
def home():
    p=""
    ticker_items = ["Quality used tires","New tires","Flat repair","Mounting & balancing","Rotation","TPMS","Brakes","Walk-ins welcome","Open 7 days"]
    tick = "".join(f"<span>{E(t)}</span>" for t in ticker_items*2)
    body=f'''
<section class="hero photo">
  <div class="bg"><img src="img/shop-night.jpg" alt="4 Big Tires shop on North Prospect Ave at night with bays open" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <span class="eyebrow">Champaign, IL · Family-owned since 2014</span>
        <h1><span class="line">Honest.</span><span class="line">Fast.</span><span class="line hl">Affordable.</span></h1>
        <p class="lead">New &amp; used tires, flat repair, balancing and brakes on North Prospect. No appointment, no upselling — most jobs in and out in about 20 minutes.</p>
        <div class="hero-ctas"><a class="btn btn-y" href="tel:{BIZ['tel']}">{IC['phone']}Call {BIZ['phone']}</a><a class="btn btn-o" href="#decoder">Check my tire size</a></div>
        <div class="chips"><span class="chip"><span class="stars">★★★★★</span><b>{BIZ['rating']}</b> · {BIZ['reviews']} Google reviews</span><span class="chip"><b>Walk-ins</b> welcome</span><span class="chip">Open <b>7 days</b></span></div>
      </div>
      <div class="hero-side">
        <div class="glass red"><small>Quality used tires</small><strong>In stock</strong><em>Mounted &amp; balanced</em></div>
        <div class="glass"><small>Most jobs</small><strong>~20 min</strong></div>
      </div>
    </div>
  </div>
</section>
<div class="ticker" aria-hidden="true"><div class="ticker-track">{tick}</div></div>

<section class="sec"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">What we do</span><h2>Everything your tires <span class="hl">need.</span></h2></div><p>From a quality used tire to a full set of new ones, a nail in the tread to a squealing brake — done right, done fast, priced fair.</p></div>
  {svc_cards(p)}
</div></section>

{DECODER}

<section class="sec light"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Why 4 Big Tires</span><h2>Real talk. Real tires.</h2></div><p>We've built this shop one customer at a time since 2014. Here's how we keep them.</p></div>
  <div class="why-grid">
    <div class="why rv"><div class="n">0<sup>$</sup></div><h3>No upselling</h3><p>We tell you what you actually need — even when that's "nothing yet."</p></div>
    <div class="why rv"><div class="n">20<sup>min</sup></div><h3>In &amp; out fast</h3><p>Most tire jobs are done in about 20 minutes. Walk in, roll out.</p></div>
    <div class="why rv"><div class="n">7<sup>days</sup></div><h3>Open every day</h3><p>Mon–Sat 9–7, Sunday 10–4. Flats don't wait for Monday.</p></div>
    <div class="why rv"><div class="n">10<sup>+yrs</sup></div><h3>Family-owned</h3><p>Serving Champaign–Urbana neighbors since 2014.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap two">
  <div class="rv"><span class="eyebrow">The shop</span><h2 style="margin:14px 0 20px">Fresh look. <span class="hl">Same</span> honest service.</h2>
    <p class="lead" style="margin-bottom:18px">We've remodeled — new signage, bright bays, and a clean, comfortable lobby to wait in. What hasn't changed: fair prices and straight answers.</p>
    <ul class="check" style="list-style:none;display:grid;gap:10px;margin:0 0 28px;padding:0">
      <li style="padding-left:30px;position:relative">✔︎ New &amp; used tires in stock every day</li>
      <li style="padding-left:30px;position:relative">✔︎ Comfortable waiting area while we work</li>
      <li style="padding-left:30px;position:relative">✔︎ Minutes from I-74 Exit 181</li></ul>
    <a class="btn btn-y" href="about.html">Our story</a></div>
  <div class="gallery rv">
    <figure class="photo-card tall"><img src="img/shop-dusk.jpg" alt="4 Big Tires storefront with New and Used Tires, Repair and Brakes bays" loading="lazy"><figcaption>1306 N Prospect Ave</figcaption></figure>
    <figure class="photo-card"><img src="img/lobby.jpg" alt="Remodeled 4 Big Tires customer lobby with seating" loading="lazy"></figure>
    <figure class="photo-card"><img src="img/tire-stack.jpg" alt="Stacks of tires in the 4 Big Tires shop" loading="lazy"></figure>
    <figure class="photo-card" style="grid-column:span 2"><img src="img/lobby-night.jpg" alt="4 Big Tires logo sign in the waiting room" loading="lazy" style="object-position:50% 40%"></figure>
  </div>
</div></section>

<section class="sec light"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">How it works</span><h2>Four steps. No appointment.</h2></div></div>
  <div class="steps">
    <div class="step rv"><h3>Text or call</h3><p>Optional — send your tire size and we'll confirm stock and price.</p></div>
    <div class="step rv"><h3>Pull in</h3><p>Walk-ins welcome, first-come first-served, seven days a week.</p></div>
    <div class="step rv"><h3>Straight answer</h3><p>We inspect, explain what you need, and quote it before we start.</p></div>
    <div class="step rv"><h3>Roll out</h3><p>Most jobs are done in about 20 minutes. Back on the road.</p></div>
  </div>
</div></section>

{reviews_block(p)}

<section class="sec light"><div class="wrap">
  <div class="sec-head"><div><span class="eyebrow">Areas we serve</span><h2>Champaign County's tire shop.</h2></div><p>Drivers come from all over Champaign–Urbana and beyond. Find directions from your town.</p></div>
  <div class="area-grid">{"".join(f'<a class="area rv" href="areas/{a["slug"]}.html"><div><strong>{E(a["name"])}</strong><span>{"On Prospect Ave" if a["slug"]=="champaign" else ("Exit 181" if a["slug"]=="i-74-travelers" else a["miles"]+" mi")}</span></div><i>→</i></a>' for a in AREAS)}</div>
</div></section>

{visit_block(p)}
<section class="sec" style="padding-top:0"><div class="wrap" style="max-width:900px">
  <div class="sec-head"><div><span class="eyebrow">FAQ</span><h2>Quick answers.</h2></div><a class="btn btn-o" href="faq.html">All questions</a></div>
  {faq_block(FAQ_GENERAL[:5])}
</div></section>
{cta_block(p)}'''
    return page("index.html","4 Big Tires | New & Used Tires in Champaign, IL — Open 7 Days",
        "Family-owned tire shop in Champaign, IL since 2014. Affordable used tires, new tires, flat repair, balancing, TPMS & brakes. Walk-ins welcome. (217) 552-1558.",
        body,0,"",[faq_schema(FAQ_GENERAL[:5])],canonical=DOMAIN+"/")

def service_page(s):
    p="../"
    cr=[("Home","/"),("Services","/services"),(s["name"],"/services/"+s["slug"])]
    others=[x for x in SERVICES if x["slug"]!=s["slug"]][:3]
    rel="".join(f'<a class="svc rv" href="{x["slug"]}.html"><div class="ico">{IC[x["icon"]]}</div><h3>{E(x["name"])}</h3><p>{E(x["short"])}</p><span class="go">Learn more</span></a>' for x in others)
    areas="".join(f'<a class="pill" href="{p}areas/{a["slug"]}.html">{E(s["name"])} in {E(a["name"])}</a>' for a in AREAS[:10])
    body=f'''
<section class="phero"><div class="wrap">
  {crumbs_html([("Home","/"),("Services","/services.html"),(s["name"],"")],p)}
  <div class="phero-grid">
    <div><span class="eyebrow">{E(s["name"])} · Champaign, IL</span><h1>{s["h1"]}</h1><p class="lead">{E(s["lead"])}</p>
      <div class="hero-ctas" style="margin:28px 0 0"><a class="btn btn-y" href="tel:{BIZ['tel']}">{IC['phone']}Call {BIZ['phone']}</a><a class="btn btn-o" href="{BIZ['maps']}" target="_blank" rel="noopener">Get directions</a></div></div>
    <div class="quick"><dl><div><dt>Price</dt><dd>{E(s["price"])}</dd></div><div><dt>Typical time</dt><dd>{E(s["time"])}</dd></div><div><dt>Appointment</dt><dd>Not needed — walk in</dd></div><div><dt>Hours</dt><dd>Mon–Sat 9–7 · Sun 10–4</dd></div></dl><a class="btn btn-y" href="sms:{BIZ['tel']}?&body={E('Hi 4 Big Tires, I have a question about '+s['name'].lower()+'.')}">{IC['msg']}Text the shop</a></div>
  </div>
</div></section>
<section class="sec"><div class="wrap split">
  <article class="prose">{render_body(s["body"])}
    <h2>Questions about {E(s["name"].lower())}</h2>{faq_block(s["faq"])}
    <h2>Serving all of Champaign County</h2><p>Drivers come to us for {E(s["name"].lower())} from across the area:</p><div class="pill-row">{areas}</div>
  </article>
  {side_block(p,s["slug"])}
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">More services</span><h2>While you're here.</h2></div><a class="btn btn-o" href="{p}services.html">All services</a></div><div class="svc-grid" style="grid-template-columns:repeat(3,1fr)">{rel}</div></div></section>
{cta_block(p)}'''
    sschema={"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"description":s["desc"],"provider":{"@id":DOMAIN+"/#business"},"areaServed":[a["name"] for a in AREAS if a["slug"]!="i-74-travelers"],"url":DOMAIN+"/services/"+s["slug"]}
    return page(f"services/{s['slug']}.html", s["title"]+" | 4 Big Tires", s["desc"], body,1,"used" if s["slug"]=="used-tires" else "services",[sschema,faq_schema(s["faq"]),crumbs_schema(cr)])

def services_hub():
    p=""
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Services","")],p)}
  <span class="eyebrow">Services</span><h1>Tires, repairs &amp; <span class="hl">brakes.</span></h1><p class="lead">Eight services, one honest shop. Walk in any day — no appointment needed.</p></div></section>
<section class="sec"><div class="wrap">{svc_cards(p)}</div></section>
{DECODER}{cta_block(p)}'''
    return page("services.html","Tire Services in Champaign, IL | 4 Big Tires","New & used tires, flat repair, mounting & balancing, rotation, TPMS and brake service in Champaign, IL. Walk-ins welcome, open 7 days.",body,0,"services",[crumbs_schema([("Home","/"),("Services","/services")])])

def area_page(a):
    p="../"
    is_trav = a["slug"]=="i-74-travelers"
    nm = a["name"]
    title = ("Tire Shop Near I-74 & I-57 in Champaign, IL — Walk-In, Open 7 Days" if is_trav else f"Tires in {nm}, IL — New & Used Tires Near {nm}") + " | 4 Big Tires"
    desc = (f"Flat tire or low-pressure alert on I-74 or I-57? 4 Big Tires is minutes from Exit 181 in Champaign — walk-in, open 7 days. (217) 552-1558." if is_trav
            else f"Looking for tires near {nm}, IL? 4 Big Tires in Champaign sells affordable used tires, new tires, flat repair and brakes. Walk-ins welcome, open 7 days.")
    h1 = "Flat on the <span class='hl'>interstate?</span>" if is_trav else f"Tires for <span class='hl'>{E(nm)}</span> drivers."
    svc="".join(f'<a class="pill" href="{p}services/{s["slug"]}.html">{E(s["name"])}</a>' for s in SERVICES)
    near="".join(f"<li>{E(x)}</li>" for x in a["near"])
    others="".join(f'<a class="area" href="{x["slug"]}.html"><div><strong>{E(x["name"])}</strong><span>{"On Prospect Ave" if x["slug"]=="champaign" else ("Exit 181" if x["slug"]=="i-74-travelers" else x["miles"]+" mi")}</span></div><i>→</i></a>' for x in AREAS if x["slug"]!=a["slug"])
    faq=[(f"How far is 4 Big Tires from {nm}?" if not is_trav else "How close are you to the interstate?", (f"We're {a['miles']} miles away at 1306 N Prospect Ave, Champaign. {a['route']}" if a['slug']!='champaign' else "We're at 1306 N Prospect Ave in Champaign, just south of the I-74 Prospect Ave exit.") if not is_trav else a["route"]),
         ("Do I need an appointment?","No. Walk in any day — Mon–Sat 9 AM–7 PM, Sunday 10 AM–4 PM."),
         ("Can you check if you have my tire size before I drive over?",f"Yes. Call or text {BIZ['phone']} with your size and we'll check new and used stock and hold it for you."),
         ("How much are used tires?","Prices depend on size and tread and include mounting and balancing. Call or text your size for an exact quote.")]
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Areas","/areas.html"),(nm,"")],p)}
  <div class="phero-grid"><div><span class="eyebrow">{E(a["county"])}</span><h1>{h1}</h1><p class="lead">{E(a["intro"])}</p>
    <div class="hero-ctas" style="margin:28px 0 0"><a class="btn btn-y" href="tel:{BIZ['tel']}">{IC['phone']}Call {BIZ['phone']}</a><a class="btn btn-o" href="{BIZ['maps']}" target="_blank" rel="noopener">Directions</a></div></div>
  <div class="quick"><dl><div><dt>Distance</dt><dd>{"On Prospect Ave" if a["slug"]=="champaign" else E(a["miles"])+(" miles" if a["miles"][0].isdigit() or a["miles"].startswith("about") else "")}</dd></div><div><dt>Address</dt><dd>{BIZ['street']}, Champaign</dd></div><div><dt>Hours</dt><dd>Mon–Sat 9–7 · Sun 10–4</dd></div><div><dt>Used tires</dt><dd>In stock daily, mounted &amp; balanced</dd></div></dl><a class="btn btn-y" href="sms:{BIZ['tel']}?&body={E('Hi 4 Big Tires, I am coming from '+nm+'. Do you have my size?')}">{IC['msg']}Text your size</a></div></div>
</div></section>
<section class="sec"><div class="wrap split"><article class="prose">
  <h2>Getting here from {E(nm)}</h2><p>{E(a["route"])} Look for the 4 Big Tires sign — bays marked New &amp; Used Tires, Repair and Brakes.</p>
  <div class="callout"><p>{E(a["note"])}</p></div>
  <h2>Who we serve {("near the interstate" if is_trav else "in and around "+E(nm))}</h2><ul class="check">{near}</ul>
  <h2>Tire services for {E(nm)}</h2>
  <p>Everything is done in-house at our Champaign shop, usually while you wait. Our used tires come mounted and balanced at fair prices, and we stock new tires in all major brands.</p>
  <div class="pill-row">{svc}</div>
  <h2>Why {E(nm)+" drivers" if not is_trav else "travelers"} choose us</h2>
  <ul class="check"><li>Family-owned since 2014 — not a chain</li><li>No upselling: we tell you what you actually need</li><li>Walk-ins welcome, open seven days</li><li>{BIZ['rating']}★ average from {BIZ['reviews']} Google reviews</li></ul>
  <h2>FAQ</h2>{faq_block(faq)}
</article>{side_block(p)}</div></section>
<section class="sec light"><div class="wrap"><div class="sec-head"><div><span class="eyebrow">Nearby</span><h2>Other areas we serve</h2></div></div><div class="area-grid">{others}</div></div></section>
{visit_block(p)}{cta_block(p)}'''
    return page(f"areas/{a['slug']}.html",title,desc,body,1,"areas",[faq_schema(faq),crumbs_schema([("Home","/"),("Areas","/areas"),(nm,"/areas/"+a["slug"])])])

def areas_hub():
    p=""
    grid="".join(f'<a class="area rv" href="areas/{a["slug"]}.html"><div><strong>{E(a["name"])}</strong><span>{E(a["county"])} · {"here" if a["slug"]=="champaign" else a["miles"]+" mi"}</span></div><i>→</i></a>' for a in AREAS)
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Areas","")],p)}
  <span class="eyebrow">Service areas</span><h1>From campus to the <span class="hl">county line.</span></h1><p class="lead">One shop on North Prospect, serving drivers from all over Champaign County and Central Illinois.</p></div></section>
<section class="sec light"><div class="wrap"><div class="area-grid">{grid}</div></div></section>
{visit_block(p)}{cta_block(p)}'''
    return page("areas.html","Areas We Serve | 4 Big Tires — Champaign, Urbana, Savoy & More","4 Big Tires serves Champaign, Urbana, Savoy, Mahomet, Rantoul, St. Joseph, Tolono, Thomasboro, Monticello, Fisher and I-74 travelers. Walk-ins welcome.",body,0,"areas",[crumbs_schema([("Home","/"),("Areas","/areas")])])

def about():
    p=""
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("About","")],p)}
  <span class="eyebrow">Our story</span><h1>Built on <span class="hl">honest</span> work.</h1><p class="lead">4 Big Tires opened on North Prospect Avenue in 2014 with one simple idea: honest work and fair prices. More than ten years later, that's still the whole plan.</p></div></section>
<section class="sec"><div class="wrap two">
  <div class="prose rv"><h2>Locally owned. Locally trusted.</h2>
   <p>We're not a chain and we don't work on commission. When you pull in, you talk to people who've been fixing tires in Champaign–Urbana for over a decade. Regulars know the owner by name — and plenty of reviews mention him too.</p>
   <p>We specialize in quality used tires because we know how much a good set of tires costs, and how much a good used tire can save a family, a student, or anyone stuck with a flat on a Tuesday. Every used tire is inspected before it goes on the rack.</p>
   <p>Recently we gave the shop a fresh new look — new signage, brighter bays and a comfortable new lobby. The service you know hasn't changed a bit.</p>
   <div class="callout"><p>"Honest • Fast • Trusted" isn't a slogan we bought. It's what our customers said about us first.</p></div></div>
  <div class="gallery rv" style="grid-template-columns:1fr 1fr">
    <figure class="photo-card tall" style="grid-column:span 2"><img src="img/shop-dusk.jpg" alt="4 Big Tires remodeled storefront at dusk" loading="lazy"><figcaption>Today</figcaption></figure>
    <figure class="photo-card"><img src="img/shop-2014.jpg" alt="The original 4 Big Tires building on Prospect Ave" loading="lazy"><figcaption>Where it started</figcaption></figure>
    <figure class="photo-card"><img src="img/lobby.jpg" alt="New customer lobby" loading="lazy"><figcaption>New lobby</figcaption></figure>
  </div>
</div></section>
<section class="sec light"><div class="wrap"><div class="why-grid">
  <div class="why"><div class="n">2014</div><h3>Founded</h3><p>On North Prospect, Champaign.</p></div>
  <div class="why"><div class="n">{BIZ['rating']}★</div><h3>Rated</h3><p>Average across {BIZ['reviews']} Google reviews.</p></div>
  <div class="why"><div class="n">Daily</div><h3>New used-tire stock</h3><p>Mounted &amp; balanced.</p></div>
  <div class="why"><div class="n">7</div><h3>Days a week</h3><p>Walk-ins always welcome.</p></div>
</div></div></section>
{reviews_block(p,4)}{cta_block(p,"Come see <br>the new shop.")}'''
    return page("about.html","About 4 Big Tires | Family-Owned Tire Shop in Champaign Since 2014","4 Big Tires is a family-owned tire shop on North Prospect Ave in Champaign, IL, serving Champaign–Urbana since 2014 with honest work and fair prices.",body,0,"about",[crumbs_schema([("Home","/"),("About","/about")])])

def reviews_page():
    p=""
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Reviews","")],p)}
  <span class="eyebrow">Reviews</span><h1>Don't take <span class="hl">our</span> word for it.</h1><p class="lead">{BIZ['rating']}★ average from {BIZ['reviews']} Google reviews, plus Yelp and Nextdoor neighbors.</p>
  <div class="hero-ctas" style="margin-top:26px"><a class="btn btn-y" href="https://search.google.com/local/writereview?placeid=ChIJhaan0VbXDIgRXUU8oOeWlFw" target="_blank" rel="noopener">Leave a Google review</a><a class="btn btn-o" href="https://www.google.com/maps/place/?q=place_id:ChIJhaan0VbXDIgRXUU8oOeWlFw" target="_blank" rel="noopener">Read all on Google</a></div></div></section>
{reviews_block(p,len(REVIEWS))}
<section class="sec light"><div class="wrap two"><div><span class="eyebrow">Stories</span><h2 style="margin-top:14px">They called. We answered.</h2></div>
<div class="prose" style="color:#333"><p style="color:#333">One traveler driving from Missouri to Michigan got a low-tire alert and pulled off the highway. Another shop quoted a two-hour wait; we got them looked at and moving again much sooner.</p>
<p style="color:#333">Another customer hit a curb near their hotel on a Saturday evening and punctured a sidewall. They called the shop, we confirmed we had the tire, and the car was handled that night.</p></div></div></section>
{cta_block(p)}'''
    return page("reviews.html","Reviews | 4 Big Tires Champaign, IL — 4.6★ on Google","See what customers say about 4 Big Tires in Champaign, IL — 4.6 stars from 670+ Google reviews. Honest, fast, affordable tire service.",body,0,"reviews",[crumbs_schema([("Home","/"),("Reviews","/reviews")])])

def faq_page():
    p=""
    allq = FAQ_GENERAL + [q for s in SERVICES for q in s["faq"][:1]]
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("FAQ","")],p)}
  <span class="eyebrow">FAQ</span><h1>Questions, <span class="hl">answered.</span></h1><p class="lead">Can't find it here? Call or text {BIZ['phone']}.</p></div></section>
<section class="sec"><div class="wrap split"><div>{faq_block(allq)}</div>{side_block(p)}</div></section>{cta_block(p)}'''
    return page("faq.html","FAQ | 4 Big Tires — Used Tires, Hours, Prices & More","Answers to common questions about 4 Big Tires in Champaign, IL: hours, used tire prices, appointments, flat repair, brakes and more.",body,0,"faq",[faq_schema(allq),crumbs_schema([("Home","/"),("FAQ","/faq")])])

def contact():
    p=""
    opts="".join(f"<option>{E(s['name'])}</option>" for s in SERVICES)
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Contact","")],p)}
  <span class="eyebrow">Contact</span><h1>Call, text, or <span class="hl">just show up.</span></h1><p class="lead">Walk-ins are always welcome. Want us to check stock first? Send your tire size below.</p></div></section>
<section class="sec"><div class="wrap two" style="align-items:start">
  <div class="panel rv"><h3 style="font-size:32px;margin-bottom:18px">Request a quote</h3>
    <form class="form" id="quote">
      <div class="row"><label>Name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label></div>
      <div class="row"><label>Service<select name="service">{opts}</select></label><label>Tire size<input name="size" placeholder="e.g. 225/65R17"></label></div>
      <label>Vehicle<input name="vehicle" placeholder="Year, make, model"></label>
      <label>Notes<textarea name="msg" placeholder="Anything we should know?"></textarea></label>
      <div class="acts"><button class="btn btn-y" type="submit" value="text">{IC['msg']}Send by text</button><button class="btn btn-o" type="submit" value="email">{IC['mail']}Send by email</button></div>
      <p class="note">Opens your phone's messages or email with your request filled in. Or call {BIZ['phone']}.</p>
    </form></div>
  <div class="rv"><div class="info-list" style="gap:22px;font-size:18px">
    <a href="tel:{BIZ['tel']}">{IC['phone']}<span><b>{BIZ['phone']}</b><br><small style="color:var(--mute)">Call or text</small></span></a>
    <a href="mailto:{BIZ['email']}">{IC['mail']}<span><b>{BIZ['email']}</b></span></a>
    <a href="{BIZ['maps']}" target="_blank" rel="noopener">{IC['pin']}<span><b>{BIZ['street']}</b><br>Champaign, IL {BIZ['zip']}</span></a>
    <div>{IC['clock']}<span><b>Mon–Sat 9 AM–7 PM</b><br>Sunday 10 AM–4 PM</span></div></div>
    <figure class="photo-card" style="margin-top:30px"><img src="img/shop-night.jpg" alt="4 Big Tires at night" loading="lazy"></figure></div>
</div></section>
{visit_block(p)}'''
    return page("contact.html","Contact 4 Big Tires | (217) 552-1558 — 1306 N Prospect Ave, Champaign","Contact 4 Big Tires in Champaign, IL. Call or text (217) 552-1558, visit 1306 N Prospect Ave, or request a tire quote online. Open 7 days.",body,0,"contact",[crumbs_schema([("Home","/"),("Contact","/contact")])])

def sitemap_page():
    p=""
    core=[("Home","index.html"),("Services","services.html"),("Areas we serve","areas.html"),("About","about.html"),("Reviews","reviews.html"),("FAQ","faq.html"),("Contact","contact.html")]
    col=lambda items:"".join(f'<li><a href="{u}">{E(n)}</a></li>' for n,u in items)
    body=f'''<section class="phero"><div class="wrap">{crumbs_html([("Home","/"),("Sitemap","")],p)}<span class="eyebrow">Sitemap</span><h1>Every <span class="hl">page.</span></h1></div></section>
<section class="sec"><div class="wrap"><div class="foot-grid" style="grid-template-columns:repeat(3,1fr)">
<div><h4>Main pages</h4><ul>{col(core)}</ul></div>
<div><h4>Services</h4><ul>{col([(x["name"],"services/"+x["slug"]+".html") for x in SERVICES])}</ul></div>
<div><h4>Areas</h4><ul>{col([(x["name"] if x["slug"]=="i-74-travelers" else "Tires in "+x["name"],"areas/"+x["slug"]+".html") for x in AREAS])}</ul></div>
</div><p style="margin-top:40px;color:var(--mute)">XML sitemap for search engines: <a class="hl" href="sitemap.xml">sitemap.xml</a></p></div></section>'''
    return page("sitemap.html","Sitemap | 4 Big Tires","All pages on the 4 Big Tires website: services, service areas, reviews, FAQ and contact.",body,0)

def notfound():
    body=f'''<section class="notfound"><div class="wrap"><span class="eyebrow">404</span><h1 style="margin:16px 0">Flat <span class="hl">page.</span></h1><p class="lead" style="margin:0 auto 26px">This page doesn't exist — but we can still fix your tire.</p><div class="hero-ctas" style="justify-content:center"><a class="btn btn-y" href="/">Go home</a><a class="btn btn-o" href="tel:{BIZ['tel']}">Call {BIZ['phone']}</a></div></div></section>'''
    return page("404.html","Page not found | 4 Big Tires","Page not found.",body,0)

# ---------------------------------------------------------------- write
def write(rel, content):
    path=os.path.join(OUT,rel); os.makedirs(os.path.dirname(path),exist_ok=True)
    open(path,"w").write(content)

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT,"assets"),os.path.join(OUT,"assets"))
    shutil.copytree(os.path.join(ROOT,"img"),os.path.join(OUT,"img"))
    pages={"index.html":home(),"services.html":services_hub(),"areas.html":areas_hub(),"about.html":about(),"reviews.html":reviews_page(),"faq.html":faq_page(),"contact.html":contact(),"404.html":notfound(),"sitemap.html":sitemap_page()}
    for s in SERVICES: pages[f"services/{s['slug']}.html"]=service_page(s)
    for a in AREAS: pages[f"areas/{a['slug']}.html"]=area_page(a)
    for k,v in pages.items(): write(k,v)
    today=date.today().isoformat()
    urls=[u for u in pages if u!="404.html"]
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(
        f'  <url><loc>{DOMAIN}/{"" if u=="index.html" else u.replace(".html","")}</loc><lastmod>{today}</lastmod><priority>{"1.0" if u=="index.html" else "0.8"}</priority></url>\n' for u in urls)+'</urlset>\n'
    write("sitemap.xml",sm)
    write("robots.txt",f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    write("vercel.json",json.dumps({"cleanUrls":True,"trailingSlash":False,
        "redirects":[{"source":"/index","destination":"/","permanent":True}],
        "headers":[{"source":"/(img|assets)/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=604800"}]}]},indent=2))
    print(len(pages),"pages written")

if __name__=="__main__": main()
