"""Static site generator for the Naipaul's Tours & Travel concept site.
Run: python _build/build.py   (writes the html pages into the site root)
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape

NAME = "Naipaul's Tours & Travel"
LEGAL = "Naipaul's Tours & Travel Service Ltd"
PHONE1, PHONE1_T = "(868) 623-5516", "+18686235516"
PHONE2, PHONE2_T = "(868) 623-8089", "+18686238089"
EMAIL = "lnaipaul2011@gmail.com"
ADDR1 = "1st Floor, Port Authority Building"
ADDR2 = "Dock Road, Port of Spain"
MAP = "https://www.google.com/maps?q=10.652513,-61.519122&z=16&output=embed"
MAPLINK = "https://www.google.com/maps/search/?api=1&query=10.652513,-61.519122"
URL = "https://werty573.github.io/naipaul-travel/"

# Board rows: city, airport code, what people usually go for
BOARD = [
    ("Miami", "MIA", "Shopping and family"),
    ("New York", "JFK", "Family visits"),
    ("Toronto", "YYZ", "Family visits"),
    ("Tobago", "TAB", "Long weekend"),
    ("Barbados", "BGI", "Beach week"),
    ("Orlando", "MCO", "Theme parks"),
    ("London", "LGW", "City break"),
    ("Grenada", "GND", "Island hop"),
    ("Fort Lauderdale", "FLL", "Shopping"),
    ("St. Lucia", "UVF", "Honeymoon"),
    ("Caracas", "CCS", "Business"),
    ("Georgetown", "GEO", "Family visits"),
]

TRIPS = [
    # slug, place, region, img, blurb, good-for, we arrange
    ("miami", "Miami", "north-america", "miami",
     "Shopping trips, cruises out of Port Miami and family visits.",
     "4 to 7 nights", ["Return flights", "Hotel near Dolphin Mall or Brickell", "Airport transfers", "Car rental"]),
    ("new-york", "New York", "north-america", "newyork",
     "Christmas visits, Labour Day in Brooklyn and first trips to the city.",
     "5 to 10 nights", ["Flights to JFK or Newark", "Hotel or family stay", "Travel insurance", "Seat and baggage add-ons"]),
    ("toronto", "Toronto", "north-america", "toronto",
     "Caribana weekends, graduations and long stays with family.",
     "7 to 14 nights", ["Flights to Pearson", "eTA and visa guidance", "Hotel in the city", "Travel insurance"]),
    ("london", "London", "europe", "london",
     "City breaks, school trips and connections onward to Europe.",
     "7 to 10 nights", ["Flights to Gatwick", "Central London hotel", "Rail and day trips", "Travel insurance"]),
    ("barbados", "Barbados", "caribbean", "barbados",
     "A short hop for a beach week, Crop Over or a wedding.",
     "3 to 5 nights", ["Inter-island flights", "Beachfront hotel", "Airport transfers", "Island tour"]),
    ("grenada", "Grenada", "caribbean", "grenada",
     "Grand Anse Beach, Spicemas and quiet family holidays.",
     "3 to 5 nights", ["Inter-island flights", "Hotel or villa", "Airport transfers", "Day tours"]),
    ("tobago", "Tobago", "tobago", "tobago",
     "Pigeon Point, Store Bay and a long weekend without leaving home.",
     "2 to 4 nights", ["Flights to Tobago", "Hotel or guesthouse", "Car rental", "Reef and Nylon Pool tour"]),
]

SERVICES = [
    ("airplane-tilt", "Flights", "Return, one way and multi-city tickets on the regional and international airlines, with an agent checking the fare rules for you.", "wing"),
    ("suitcase-rolling", "Holiday packages", "Flight, hotel and transfers put together in one booking, so you deal with one office instead of five websites.", "barbados"),
    ("boat", "Cruises", "Caribbean and Alaska sailings, with flights to the port and a hotel the night before.", "cruise"),
    ("users-three", "Group and church trips", "Schools, churches, sports teams and family reunions, with one point of contact for everyone.", None),
    ("shield-check", "Travel insurance", "Medical and trip cover that matches where you are going and how long you will stay.", None),
    ("identification-card", "Visa and document help", "Checklists and form guidance for US, Canada and UK applications before you book.", None),
]

TOURS = [
    ("maracas", "Maracas Bay and the North Coast", "maracas", "About 4 hours",
     "Over the Saddle Road to the lookout and down to the bay for a swim and bake and shark.",
     ["Pickup at the cruise terminal or your hotel", "Lookout stops on the North Coast Road", "Free time at Maracas Bay"]),
    ("caroni", "Caroni Swamp and the scarlet ibis", "ibis", "About 3.5 hours, late afternoon",
     "A boat ride through the mangroves to watch the national bird fly in to roost at sunset.",
     ["Return road transfer", "Guided boat tour", "Sunset roosting at the islands"]),
    ("asa-wright", "Asa Wright and the Northern Range", "asawright", "About 6 hours",
     "Rainforest, hummingbirds and a waterfall walk in the hills above Arima.",
     ["Drive through the Arima Valley", "Nature centre visit", "Short guided trail walk"]),
    ("city", "Port of Spain city tour", "waterfront", "About 3 hours",
     "The Savannah, the Magnificent Seven, the Red House and the view from Fort George.",
     ["Pickup at the cruise terminal", "Queen's Park Savannah", "Fort George lookout"]),
]

FAQ = [
    ("Can I book with you if I live outside Port of Spain?",
     "Yes. Most bookings are handled by phone and email, and tickets and itineraries are sent to your phone. You only need to come in if you would rather pay or sign in person."),
    ("Do you only sell packages, or can I book just a flight?",
     "Both. Plenty of people come to us for a single ticket. We can also add a hotel, transfers or insurance later if you decide you want them."),
    ("Can you help with a US or Canadian visa?",
     "We can walk you through the forms, the document checklist and the appointment process. The decision always rests with the embassy or high commission."),
    ("Do you arrange tours for cruise passengers?",
     "Yes. Our office is right at the port, so we can arrange half-day and full-day island tours that get you back to the ship in good time."),
    ("Can a group pay in instalments?",
     "For school, church and family group trips we can set up a payment schedule. Call the office and we will explain how it works for your group."),
    ("What do I need to get a quote?",
     "Where you want to go, rough dates and how many people are travelling. That is enough for us to start looking."),
]

PAGES = [("index.html", "Home"), ("trips.html", "Trips and flights"), ("tours.html", "Island tours"), ("contact.html", "Visit us")]

CREDITS = json.load(open(os.path.join(ROOT, "_build", "credits.json"), encoding="utf-8"))


def icon(n, cls=""):
    return f'<i class="ph ph-{n} {cls}" aria-hidden="true"></i>'


def head(title, desc, page):
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#F2F4F5">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{URL}img/tobago.webp">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23E4572E'/%3E%3Ctext x='32' y='44' font-family='Arial' font-weight='700' font-size='34' text-anchor='middle' fill='%23fff'%3EN%3C/text%3E%3C/svg%3E">
<script>try{{var t=localStorage.getItem('ntt-theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700&family=Figtree:ital,wght@0,400;0,500;0,600;1,400&family=JetBrains+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/fill/style.css">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body data-page="{page}">
<div class="concept">Concept website by Portside Digital for {E(LEGAL)}. Forms on this demo do not send anything.</div>
"""


def nav(page):
    links = "".join(
        f'<a href="{href}"{" aria-current=page" if href == page else ""}>{E(label)}</a>'
        for href, label in PAGES[1:]
    )
    return f"""<header class="nav" id="top">
  <div class="nav-in">
    <a class="brand" href="index.html" aria-label="{E(NAME)} home">
      <span class="mark">N</span>
      <span class="brand-t"><b>Naipaul's</b><small>Tours &amp; Travel</small></span>
    </a>
    <nav class="nav-links" aria-label="Main">{links}</nav>
    <div class="nav-act">
      <a class="nav-tel" href="tel:{PHONE1_T}">{icon('phone')}<span>623-5516</span></a>
      <button class="theme-t" type="button" data-theme-toggle aria-label="Switch colour theme">{icon('moon', 'i-moon')}{icon('sun', 'i-sun')}</button>
      <a class="btn btn-acc" href="contact.html#quote">Get a quote</a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu">{icon('list')}</button>
    </div>
  </div>
  <div class="mnav" id="mnav" hidden>
    {''.join(f'<a href="{h}">{E(l)}</a>' for h, l in PAGES)}
    <a class="btn btn-acc" href="contact.html#quote">Get a quote</a>
    <a class="btn btn-ghost" href="tel:{PHONE1_T}">{icon('phone')} Call {PHONE1}</a>
  </div>
</header>
<main id="main">
"""


def footer():
    cr = "; ".join(
        f'<a href="{E(c[4])}" rel="noopener" target="_blank">{E(c[0].replace("-", " ").title())}</a> by {E(c[2] or "unknown")} ({E(c[3])})'
        for c in CREDITS
    )
    return f"""</main>
<footer class="foot">
  <div class="foot-in">
    <div class="foot-brand">
      <a class="brand" href="index.html"><span class="mark">N</span><span class="brand-t"><b>Naipaul's</b><small>Tours &amp; Travel</small></span></a>
      <p>Flights, holidays, cruises and island tours, booked from our office at the Port of Spain waterfront.</p>
    </div>
    <div>
      <h3>Office</h3>
      <p>{ADDR1}<br>{ADDR2}<br>Trinidad and Tobago</p>
    </div>
    <div>
      <h3>Phone and email</h3>
      <p><a href="tel:{PHONE1_T}">{PHONE1}</a><br><a href="tel:{PHONE2_T}">{PHONE2}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    </div>
    <div>
      <h3>Pages</h3>
      <p>{'<br>'.join(f'<a href="{h}">{E(l)}</a>' for h, l in PAGES)}</p>
    </div>
  </div>
  <div class="foot-base">
    <p>&copy; 2026 {E(LEGAL)}. Concept design by Portside Digital.</p>
    <p class="credits">Photos from Wikimedia Commons: {cr}.</p>
  </div>
</footer>
<div class="dock" aria-label="Quick contact">
  <a href="tel:{PHONE1_T}">{icon('phone')} Call</a>
  <a href="mailto:{EMAIL}">{icon('envelope-simple')} Email</a>
  <a class="dock-acc" href="contact.html#quote">{icon('paper-plane-tilt')} Quote</a>
</div>
<script src="assets/app.js" defer></script>
</body>
</html>
"""


def board_html(rows=6):
    data = json.dumps(BOARD)
    r = ""
    for i, (city, code, why) in enumerate(BOARD[:rows]):
        r += f"""<li class="b-row" data-i="{i}"><a href="contact.html?to={E(city)}#quote">
  <span class="b-city flap" data-w="15">{E(city)}</span>
  <span class="b-code flap" data-w="3">{code}</span>
  <span class="b-why">{E(why)}</span>
  <span class="b-go">Quote {icon('arrow-up-right')}</span></a></li>"""
    return f"""<div class="board" aria-label="Popular routes from Port of Spain">
  <div class="b-head"><span>{icon('airplane-takeoff')} Popular from POS</span><span class="b-clock" aria-hidden="true"></span></div>
  <div class="b-cols" aria-hidden="true"><span>Destination</span><span>Code</span><span>Usually for</span><span></span></div>
  <ol class="b-list">{r}</ol>
  <script type="application/json" id="board-data">{data}</script>
</div>"""


def trip_card(t, cls="trip"):
    slug, place, region, img, blurb, nights, arr = t
    return f"""<article class="{cls}" data-region="{region}" id="{slug}">
  <div class="trip-img"><img src="img/{img}.webp" alt="{E(place)}" loading="lazy" width="640" height="440"></div>
  <div class="trip-b">
    <div class="trip-top"><h3>{E(place)}</h3><span class="nights">{icon('moon-stars')} {E(nights)}</span></div>
    <p>{E(blurb)}</p>
    <ul class="ticks">{''.join(f'<li>{icon("check")}{E(a)}</li>' for a in arr)}</ul>
    <a class="link" href="contact.html?to={E(place)}#quote">Ask about {E(place)} {icon('arrow-right')}</a>
  </div>
</article>"""


def index():
    s = head(f"{NAME} | Flights, holidays and island tours from Port of Spain",
             "Flights, holiday packages, cruises and island tours, booked by a real travel agent at the Port Authority Building, Port of Spain.", "home")
    s += nav("index.html")
    s += f"""
<section class="hero">
  <img class="hero-img" src="img/tobago.webp" alt="The thatched jetty at Pigeon Point, Tobago" fetchpriority="high" width="1600" height="1200">
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-in">
    <div class="hero-copy rv">
      <h1>Your next trip starts here.</h1>
      <p>Flights, holidays and island tours, booked by a real agent at our Port of Spain office on Dock Road.</p>
      <div class="cta-row">
        <a class="btn btn-acc btn-lg" href="contact.html#quote">Get a quote {icon('arrow-right')}</a>
        <a class="btn btn-glass btn-lg" href="tel:{PHONE1_T}">{icon('phone')} {PHONE1}</a>
      </div>
    </div>
    <div class="rv rv-2">{board_html()}</div>
  </div>
</section>

<section class="sec services">
  <div class="wrap">
    <h2 class="h2">Everything for the trip, from one office.</h2>
    <div class="bento">"""
    for i, (ic, t, d, img) in enumerate(SERVICES):
        bg = f'<img src="img/{img}.webp" alt="" loading="lazy">' if img else ""
        s += f"""
      <article class="cell c{i} {'has-img' if img else 'tint'} rv">{bg}
        <div class="cell-b">{icon(ic, 'cell-i')}<h3>{E(t)}</h3><p>{E(d)}</p></div>
      </article>"""
    s += """
    </div>
  </div>
</section>

<section class="sec rail-sec">
  <div class="wrap rail-head">
    <h2 class="h2">Where Trinidad is flying this season.</h2>
    <div class="rail-ctl">
      <button type="button" class="rbtn" data-rail="-1" aria-label="Previous trips">""" + icon('arrow-left') + """</button>
      <button type="button" class="rbtn" data-rail="1" aria-label="Next trips">""" + icon('arrow-right') + """</button>
    </div>
  </div>
  <div class="rail" tabindex="0" aria-label="Popular trips">"""
    for t in TRIPS:
        s += trip_card(t, "trip rail-card")
    s += f"""
  </div>
  <div class="wrap"><a class="link more" href="trips.html">See all trips and flight options {icon('arrow-right')}</a></div>
</section>

<section class="sec steps-sec">
  <div class="wrap steps-grid">
    <div class="steps-photo rv"><img src="img/wing.webp" alt="Sunset over the clouds from an aeroplane window" loading="lazy" width="1080" height="1440"></div>
    <div>
      <h2 class="h2">How booking with us works.</h2>
      <ol class="pass-list">
        <li class="pass rv"><span class="pass-n">1</span><div><h3>Tell us where and when</h3><p>Call, email or send the quote form. Rough dates are fine.</p></div>{icon('chat-circle-text', 'pass-i')}</li>
        <li class="pass rv"><span class="pass-n">2</span><div><h3>We compare the options</h3><p>An agent checks airlines, routes, baggage rules and hotels, then sends you the best few.</p></div>{icon('list-magnifying-glass', 'pass-i')}</li>
        <li class="pass rv"><span class="pass-n">3</span><div><h3>Confirm and pay</h3><p>Pay at the office or arrange payment with us. Nothing is booked until you say yes.</p></div>{icon('seal-check', 'pass-i')}</li>
        <li class="pass rv"><span class="pass-n">4</span><div><h3>Documents on your phone</h3><p>E-tickets, hotel vouchers and your itinerary, sent by email and ready to show at the airport.</p></div>{icon('device-mobile', 'pass-i')}</li>
      </ol>
    </div>
  </div>
</section>

<section class="port">
  <img src="img/ibis.webp" alt="Scarlet ibis roosting in the mangroves of Caroni Swamp" loading="lazy" width="1280" height="853">
  <div class="port-shade" aria-hidden="true"></div>
  <div class="wrap port-in">
    <div class="port-copy rv">
      <h2>In port for the day? See Trinidad.</h2>
      <p>Our office is steps from the cruise terminal. Pick a half-day or full-day tour and we get you back to the ship on time.</p>
      <a class="btn btn-acc" href="tours.html">See island tours {icon('arrow-right')}</a>
    </div>
    <ul class="port-list rv rv-2">"""
    for slug, title, img, dur, d, inc in TOURS:
        s += f'<li><a href="tours.html#{slug}"><img src="img/{img}.webp" alt="" loading="lazy"><span><b>{E(title)}</b><small>{icon("clock")} {E(dur)}</small></span>{icon("arrow-up-right")}</a></li>'
    s += f"""</ul>
  </div>
</section>

<section class="sec visit">
  <div class="wrap visit-grid">
    <div class="visit-copy rv">
      <h2 class="h2">Come in and talk it through.</h2>
      <p class="lead">Some trips are easier to plan across a desk. You will find us on the first floor of the Port Authority Building on Dock Road.</p>
      <dl class="facts">
        <div><dt>{icon('map-pin')} Office</dt><dd>{ADDR1}<br>{ADDR2}</dd></div>
        <div><dt>{icon('phone')} Phone</dt><dd><a href="tel:{PHONE1_T}">{PHONE1}</a><br><a href="tel:{PHONE2_T}">{PHONE2}</a></dd></div>
        <div><dt>{icon('envelope-simple')} Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt>{icon('clock')} Hours</dt><dd>Weekdays, office hours.<br>Call ahead on public holidays.</dd></div>
      </dl>
      <a class="link" href="{MAPLINK}" target="_blank" rel="noopener">Open in Google Maps {icon('arrow-up-right')}</a>
    </div>
    <div class="map rv rv-2"><iframe src="{MAP}" title="Map to the Port Authority Building, Dock Road, Port of Spain" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>

<section class="sec faq-sec">
  <div class="wrap faq-grid">
    <h2 class="h2">Questions people ask at the counter.</h2>
    <div class="faq">"""
    for i, (q, a) in enumerate(FAQ):
        s += f'<details{" open" if i == 0 else ""}><summary>{E(q)}{icon("plus")}</summary><p>{E(a)}</p></details>'
    s += f"""</div>
  </div>
</section>

<section class="closer">
  <div class="wrap closer-in">
    <h2>Tell us where you want to go.</h2>
    <p>Send the basics and an agent comes back to you with options.</p>
    <a class="btn btn-ink btn-lg" href="contact.html#quote">Get a quote {icon('arrow-right')}</a>
  </div>
</section>
"""
    s += footer()
    return s


def trips():
    s = head(f"Trips and flights | {NAME}", "Holiday ideas and flight options from Port of Spain: Miami, New York, Toronto, London, Barbados, Grenada and Tobago.", "trips")
    s += nav("trips.html")
    s += f"""
<section class="page-hero">
  <div class="wrap">
    <h1>Trips and flights.</h1>
    <p class="lead">The places our customers ask about most. Every trip is quoted for your dates, so prices are confirmed when you enquire.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <div class="chips" role="group" aria-label="Filter trips">
      <button type="button" class="chip" aria-pressed="true" data-f="all">All</button>
      <button type="button" class="chip" aria-pressed="false" data-f="caribbean">Caribbean</button>
      <button type="button" class="chip" aria-pressed="false" data-f="tobago">Tobago</button>
      <button type="button" class="chip" aria-pressed="false" data-f="north-america">North America</button>
      <button type="button" class="chip" aria-pressed="false" data-f="europe">Europe</button>
    </div>
    <div class="trip-grid">{''.join(trip_card(t) for t in TRIPS)}</div>
    <p class="empty" hidden>No trips in this group yet. <a href="contact.html#quote">Ask us about it</a>.</p>
  </div>
</section>
<section class="sec flights">
  <div class="wrap flights-grid">
    <div>
      <h2 class="h2">Just need a ticket?</h2>
      <p class="lead">Tell us the route and dates. We check the airlines and send back the options with the baggage and change rules spelled out.</p>
      <a class="btn btn-acc" href="contact.html?type=flights#quote">Request a fare {icon('arrow-right')}</a>
    </div>
    <ul class="ftypes">
      <li>{icon('arrows-left-right')}<div><b>Return and one way</b><span>Regional and long-haul routes from Piarco and Tobago.</span></div></li>
      <li>{icon('path')}<div><b>Multi-city</b><span>Fly into one city and home from another.</span></div></li>
      <li>{icon('student')}<div><b>Students</b><span>Term-time flights and extra baggage for the move.</span></div></li>
      <li>{icon('wheelchair')}<div><b>Assistance</b><span>Wheelchair service and help for older travellers, requested with the booking.</span></div></li>
      <li>{icon('baby')}<div><b>Travelling with children</b><span>Infant seats, bassinets and the consent letters you may need.</span></div></li>
      <li>{icon('calendar-dots')}<div><b>Busy dates</b><span>Christmas, Carnival and August. Book early and we will watch the fares.</span></div></li>
    </ul>
  </div>
</section>
"""
    s += footer()
    return s


def tours():
    s = head(f"Island tours | {NAME}", "Half-day and full-day Trinidad tours for cruise passengers and visitors: Maracas Bay, Caroni Swamp, Asa Wright and Port of Spain.", "tours")
    s += nav("tours.html")
    s += f"""
<section class="page-hero">
  <div class="wrap">
    <h1>Island tours from the port.</h1>
    <p class="lead">For cruise passengers, business visitors and anyone with a free day in Trinidad. Private and small-group tours, with pickup at the cruise terminal or your hotel.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap tour-list">"""
    for i, (slug, title, img, dur, d, inc) in enumerate(TOURS):
        s += f"""
    <article class="tour {'flip' if i % 2 else ''} rv" id="{slug}">
      <div class="tour-img"><img src="img/{img}.webp" alt="{E(title)}" loading="lazy" width="1280" height="853"></div>
      <div class="tour-b">
        <span class="nights">{icon('clock')} {E(dur)}</span>
        <h2>{E(title)}</h2>
        <p>{E(d)}</p>
        <ul class="ticks">{''.join(f'<li>{icon("check")}{E(x)}</li>' for x in inc)}</ul>
        <a class="btn btn-acc" href="contact.html?type=tour&amp;to={E(title)}#quote">Request this tour {icon('arrow-right')}</a>
      </div>
    </article>"""
    s += f"""
  </div>
</section>
<section class="sec custom">
  <div class="wrap custom-in">
    {icon('compass', 'custom-i')}
    <div>
      <h2 class="h2">Want something else?</h2>
      <p class="lead">Pitch Lake, a Tobago day trip or a full island drive. Tell us your ship times or free day and we will plan around it.</p>
    </div>
    <a class="btn btn-ink" href="contact.html?type=tour#quote">Plan a private tour</a>
  </div>
</section>
"""
    s += footer()
    return s


def contact():
    s = head(f"Visit us and get a quote | {NAME}", "Request a travel quote or visit Naipaul's Tours & Travel at the Port Authority Building, Dock Road, Port of Spain.", "contact")
    s += nav("contact.html")
    types = [("flights", "airplane-tilt", "Flights"), ("package", "suitcase-rolling", "Holiday"), ("cruise", "boat", "Cruise"), ("tour", "compass", "Island tour"), ("group", "users-three", "Group trip")]
    seg = "".join(
        f'<label class="seg-o"><input type="radio" name="type" value="{v}"{" checked" if i == 0 else ""}><span>{icon(ic)}{E(l)}</span></label>'
        for i, (v, ic, l) in enumerate(types)
    )

    def stepper(id_, label, val, mn):
        return f"""<div class="step-f"><span class="lbl" id="{id_}-l">{label}</span>
<div class="stepper" role="group" aria-labelledby="{id_}-l"><button type="button" data-step="-1" aria-label="Fewer {label.lower()}">{icon('minus')}</button><output id="{id_}" data-min="{mn}">{val}</output><button type="button" data-step="1" aria-label="More {label.lower()}">{icon('plus')}</button></div></div>"""

    s += f"""
<section class="page-hero">
  <div class="wrap">
    <h1>Get a quote.</h1>
    <p class="lead">Send the basics and an agent will come back to you with options. Prefer to talk? Call {PHONE1} or come in.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap ct">
    <form class="quote" id="quote" novalidate>
      <fieldset>
        <legend>What are you planning?</legend>
        <div class="seg">{seg}</div>
      </fieldset>
      <div class="row2">
        <div class="f"><label for="from">From</label><input id="from" name="from" value="Port of Spain (POS)" autocomplete="off"></div>
        <div class="f"><label for="to">To</label><input id="to" name="to" placeholder="City, island or tour" required autocomplete="off"><span class="err" id="to-e"></span></div>
      </div>
      <div class="row2">
        <div class="f"><label for="d1">Leaving</label><input id="d1" name="d1" type="date" required><span class="err" id="d1-e"></span></div>
        <div class="f"><label for="d2">Coming back</label><input id="d2" name="d2" type="date"><span class="help">Leave empty for one way.</span><span class="err" id="d2-e"></span></div>
      </div>
      <label class="check"><input type="checkbox" id="flex"> My dates are flexible by a few days</label>
      <div class="row3">{stepper('ad', 'Adults', 2, 1)}{stepper('ch', 'Children', 0, 0)}{stepper('inf', 'Infants', 0, 0)}</div>
      <div class="row2">
        <div class="f"><label for="n">Your name</label><input id="n" name="n" autocomplete="name" required><span class="err" id="n-e"></span></div>
        <div class="f"><label for="p">Phone</label><input id="p" name="p" type="tel" autocomplete="tel" placeholder="868-000-0000" required><span class="err" id="p-e"></span></div>
      </div>
      <div class="f"><label for="e">Email</label><input id="e" name="e" type="email" autocomplete="email"><span class="help">Optional. We send itineraries here.</span><span class="err" id="e-e"></span></div>
      <div class="f"><label for="m">Anything else?</label><textarea id="m" name="m" rows="3" placeholder="Hotel area, budget, special assistance"></textarea></div>
      <fieldset class="pref">
        <legend>How should we reply?</legend>
        <label class="pill-o"><input type="radio" name="pref" value="call" checked><span>Phone call</span></label>
        <label class="pill-o"><input type="radio" name="pref" value="email"><span>Email</span></label>
      </fieldset>
      <button class="btn btn-acc btn-lg" type="submit">Send request {icon('paper-plane-tilt')}</button>
      <p class="help">Demo form. Nothing is sent from this concept site.</p>
    </form>
    <aside class="ct-side">
      <div class="done" hidden aria-live="polite">
        {icon('check-circle', 'done-i')}
        <h2>Request received.</h2>
        <p>Your reference is <b class="ref"></b>. An agent would now call you back with options.</p>
        <p class="sum"></p>
        <button type="button" class="btn btn-ghost again">Start another request</button>
      </div>
      <div class="side-card">
        <h2>Visit the office</h2>
        <p>{ADDR1}<br>{ADDR2}</p>
        <p><a href="tel:{PHONE1_T}">{PHONE1}</a><br><a href="tel:{PHONE2_T}">{PHONE2}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <div class="map small"><iframe src="{MAP}" title="Map to the office" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
      </div>
    </aside>
  </div>
</section>
"""
    s += footer()
    return s


def notfound():
    s = head(f"Page not found | {NAME}", "Page not found.", "404")
    s += nav("")
    s += f"""
<section class="page-hero nf">
  <div class="wrap">
    <p class="nf-code">404</p>
    <h1>This flight has been cancelled.</h1>
    <p class="lead">The page you wanted is not here. Head back home or ask us directly.</p>
    <div class="cta-row"><a class="btn btn-acc" href="index.html">Back to home</a><a class="btn btn-ghost" href="tel:{PHONE1_T}">{icon('phone')} {PHONE1}</a></div>
  </div>
</section>
"""
    s += footer()
    return s


for fn, f in [("index.html", index), ("trips.html", trips), ("tours.html", tours), ("contact.html", contact), ("404.html", notfound)]:
    out = f()
    assert "—" not in out and "–" not in out, fn + " has a dash"
    open(os.path.join(ROOT, fn), "w", encoding="utf-8").write(out)
print("built")
