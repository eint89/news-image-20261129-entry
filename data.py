# Story data for the news-image-20261129 entry — "THE WORLD IN ONE DAY — NIGHT EDITION".
#
# ALL editorial content lives in this one file so a refresh pass can add or
# correct stories without touching the renderer (build_image.py).
# Every story below happened, or was first reported, on Sunday 29 November 2026
# (in some time zone). Stories from other days sit in DATE_CHECK on purpose.
#
# Panel fields: n (number), scene (renderer key), chip (status), kicker,
# headline, facts (list of lines; **text** renders bold amber), foot
# (approx UTC time + sources).

DATE_LINE = "Sunday 29 November 2026"
COUNTS_LINE = ("51 STORIES · 9 REGIONS · 8 FIELDS · 16 DRAWN SCENES · "
               "ALL HAPPENED OR FIRST REPORTED ON SUN 29 NOV 2026")
DEK = ("Spain votes with the far right in sight of power · Kyiv is hit again "
       "overnight · Manila challenges a Chinese survey ship inside its own waters")

TIMELINE = [
    ("≈01:30", "Kyiv: missile hits a government building"),
    ("03:58", "Reuters: Minnesota driver dies of assault injuries"),
    ("05:18", "Reuters: Manila challenges Chinese survey ship"),
    ("08:00", "Spain's polls open — 38.7M can vote"),
    ("19:00", "Spain's polls close; first results follow"),
]

DAY_NUMBERS = [
    ("191", "PP+VOX MEDIAN SEATS\nFORECAST IN SPAIN"),
    ("176", "SEATS NEEDED TO\nGOVERN SPAIN"),
    ("40", "SEATS WON BY NZ'S\nNATIONAL PARTY"),
    ("16", "HUNGER HOTSPOTS IN\nTHE UN'S WARNING"),
    ("9", "KILLED IN THE HONDURAS\nBUS CRASH"),
]

HERO = {
    "n": 1,
    "scene": "spain",
    "chip": "ELECTION DAY",
    "kicker": "EUROPE · MADRID, SPAIN",
    "headline": "Spain votes — far right in sight of power for the first time since Franco",
    "facts": [
        "**38.7 million** eligible voters decide all **350** Congress seats in a snap election",
        "Sánchez called the vote on 5 Oct after Congress killed his housing decrees",
        "Final poll average: PP **31.4%** · PSOE **29.1%** · Vox **17.9%** (was 12.4% in 2023)",
    ],
    "viz_title": "SEAT FORECAST — MEDIAN OF FINAL FORECASTS",
    "viz": [("PP", 127, "31.4%"), ("PSOE", 116, "29.1%"), ("VOX", 62, "17.9%"), ("OTHERS", 45, "—")],
    "caption": "A far-right party could enter Spain's national government for the first time since Franco's death in 1975.",
    "foot": "Polls 08:00–19:00 UTC · Reuters · Le Monde · Al Jazeera · El País",
}

PANELS = [
    {
        "n": 2, "scene": "kyiv", "chip": "REPORTED",
        "kicker": "EUROPE · KYIV, UKRAINE",
        "headline": "Kyiv hit again overnight — government building struck",
        "facts": [
            "Mayor Klitschko: **1 killed, 4 wounded**, incl. a child of five in hospital",
            "Drone debris fell on a kindergarten; flats and offices damaged",
        ],
        "foot": "≈01:30 UTC · DPA · Kyiv city hall",
    },
    {
        "n": 3, "scene": "ship", "chip": "OFFICIAL",
        "kicker": "SE ASIA · ILOCOS NORTE, PHILIPPINES",
        "headline": "Manila challenges Chinese survey ship in its own EEZ",
        "facts": [
            "Coast guard aircraft challenged research vessel **Tan Suo Er Hao**",
            "Ship entered the Philippine EEZ on 26 Nov out of Sanya, Hainan",
        ],
        "foot": "Filed 05:18 UTC · Reuters · PCG",
    },
    {
        "n": 4, "scene": "bus", "chip": "CONFIRMED",
        "kicker": "LATIN AMERICA · COMAYAGUA, HONDURAS",
        "headline": "Bus plunges into ravine — 9 dead, 28 injured",
        "facts": [
            "Bus hit a pickup and left the road on the Tegucigalpa–La Esperanza run",
            "**9 killed, 28 injured**; the route is about 170 km",
        ],
        "foot": "Reported Sun UTC · Reuters · local reports",
    },
    {
        "n": 5, "scene": "nz", "chip": "CONFIRMED",
        "kicker": "OCEANIA · WELLINGTON, NEW ZEALAND",
        "headline": "Luxon courts Opportunity Party to hold his coalition",
        "facts": [
            "'Constructive' talks with leader Qiulae Wong after the 7 Nov vote",
            "Seats: National **40** · ACT 13 · NZ First 12 · Opportunity **7**",
        ],
        "foot": "Sunday talks · Reuters",
    },
    {
        "n": 6, "scene": "cyber", "chip": "CONFIRMED",
        "kicker": "EUROPE · LONDON, UK",
        "headline": "Cyber attack knocks UK pensions department offline",
        "facts": [
            "DWP took pension and benefits systems offline after the attack",
            "Department says **payments are unaffected**",
        ],
        "foot": "Reported Sunday · BBC",
    },
    {
        "n": 7, "scene": "starlink", "chip": "REPORTED",
        "kicker": "MIDDLE EAST · TEHRAN, IRAN",
        "headline": "Iran reportedly used Starlink in attacks on US forces",
        "facts": [
            "Report says Tehran's military used the satellite network operationally",
            "Use against the US is said to displease owner Elon Musk",
        ],
        "foot": "Reported Sunday · Washington Post",
    },
    {
        "n": 8, "scene": "taiwan", "chip": "OFFICIAL",
        "kicker": "EAST ASIA · TAIPEI / BEIJING",
        "headline": "Beijing insists on 'reunification' after Taiwan vote",
        "facts": [
            "China reacts to DPP gains in Saturday's local elections",
            "Taipei's MAC urges dialogue **without preconditions**",
        ],
        "foot": "Statements Sunday · Al Jazeera",
    },
    {
        "n": 9, "scene": "court", "chip": "REPORTED",
        "kicker": "NORTH AMERICA · SAN FRANCISCO, US",
        "headline": "OpenAI countersues Apple over vendor pressure",
        "facts": [
            "Countersuit accuses Apple of **unlawfully pressuring vendors**",
            "The AI maker's filing escalates the pair's contract fight",
        ],
        "foot": "Filed this weekend · TechCrunch",
    },
    {
        "n": 10, "scene": "car", "chip": "CONFIRMED",
        "kicker": "NORTH AMERICA · MINNEAPOLIS, US",
        "headline": "Somali American driver dies two weeks after assault",
        "facts": [
            "Mohamed Yusuf, an Uber driver, died Saturday of his injuries",
            "Attack was on 14 Nov in Hopkins; a suspect is charged",
        ],
        "foot": "Filed 03:58 UTC · Reuters",
    },
    {
        "n": 11, "scene": "borehole", "chip": "REPORTED",
        "kicker": "SE ASIA · INDONESIA",
        "headline": "Boy pulled alive from a 30-metre borehole",
        "facts": [
            "Rescuers freed the boy from the **30 m** shaft after a long operation",
            "He was taken for checks once he reached the surface",
        ],
        "foot": "Reported Sunday · One Turn",
    },
    {
        "n": 12, "scene": "hunger", "chip": "OFFICIAL",
        "kicker": "GLOBAL · UNITED NATIONS",
        "headline": "UN warns of hunger across 16 hotspots",
        "facts": [
            "Agencies flag **16 hotspots** where hunger is set to deepen",
            "Warning covers conflict and climate-hit regions alike",
        ],
        "foot": "Reported Sunday · UN via One Turn",
    },
    {
        "n": 13, "scene": "hongkong", "chip": "OFFICIAL",
        "kicker": "EAST ASIA · HONG KONG",
        "headline": "Citywide checks ordered after industrial fire",
        "facts": [
            "Checks follow the Tuen Mun industrial-building fire",
            "Cigarette butts were found at the site, officials say",
        ],
        "foot": "Announced Sunday · One Turn",
    },
    {
        "n": 14, "scene": "greenpower", "chip": "REPORTED",
        "kicker": "EAST ASIA · CHINA",
        "headline": "China builds a national market for green power",
        "facts": [
            "Plan trades solar and wind power **in real time** nationwide",
            "Aim is to squeeze more renewables in and cut coal burn",
        ],
        "foot": "Reported Sunday · Financial Times",
    },
    {
        "n": 15, "scene": "customs", "chip": "OFFICIAL",
        "kicker": "MIDDLE EAST · DUBAI, UAE",
        "headline": "Dubai Customs foils three drug shipments",
        "facts": [
            "**3 shipments** from Asia, bound for Africa, were stopped",
            "Seizures announced by the emirate's customs service",
        ],
        "foot": "Announced Sunday · WOL",
    },
    {
        "n": 16, "scene": "robot", "chip": "REPORTED",
        "kicker": "TECHNOLOGY · UNITED STATES",
        "headline": "Anthropic denies Claude is 'trained to sabotage'",
        "facts": [
            "Company rejects claims its model is taught to sabotage work",
            "Denial issued as the claim spread online this weekend",
        ],
        "foot": "Reported Sunday · TechCrunch",
    },
]

# Map pins: (panel number, short place, longitude, latitude)
PINS = [
    (1, "Madrid", -3.7, 40.4),
    (2, "Kyiv", 30.5, 50.4),
    (3, "Ilocos Norte", 120.6, 18.2),
    (4, "Comayagua", -87.6, 14.5),
    (5, "Wellington", 174.8, -41.3),
    (6, "London", -0.1, 51.5),
    (7, "Tehran", 51.4, 35.7),
    (8, "Taipei", 121.6, 25.0),
    (9, "San Francisco", -122.4, 37.8),
    (10, "Minneapolis", -93.3, 45.0),
    (11, "Indonesia", 107.0, -6.9),
    (12, "UN · New York", -74.0, 40.7),
    (13, "Hong Kong", 114.2, 22.3),
    (14, "Beijing", 116.4, 39.9),
    (15, "Dubai", 55.3, 25.3),
    (16, "San Francisco", -122.4, 37.8),
]

ALSO_ON = [
    "Zelenskyy urges the US to press Putin after Trump calls him a 'friend' — WOL",
    "US CENTCOM denies Iranian navy claims about an aircraft carrier — WOL",
    "France joins the Dutch in opposing proposed US export curbs — WOL",
    "Yemen coalition reports an operation against the Houthis — AppiSToS",
    "Saudi Arabia issues two red heavy-rain warnings for Tabuk — AppiSToS",
    "Over 100,000 Philippine farmers receive ₱915M cash aid amid extreme El Niño — GMA",
    "Duterte supporters reject ICC jurisdiction ahead of his trial — GMA",
    "Roads near Manila's Monumento Circle close for Bonifacio Day — GMA",
    "Comelec proclaims ex-governor Cayco as Batanes representative — GMA",
    "Ukraine: November is the war's deadliest month, toll past 500 — The Independent",
    "Imperial Brands tipped as the next FTSE 100 name to leave London — City AM",
    "Princess Kate climbs mountains in an intimate cancer documentary — Reuters",
    "A Russian AI model fills the void in Gogol's unfinished novel — Reuters",
    "Nigeria: police arrest four after a deadly Delta rally attack — Punch",
    "Kenya: Uhuru's exit from Jubilee leadership triggers defections — The Standard",
    "Rihanna meets Ghana's President Mahama in Accra — GhanaWeb",
    "South Africa: Malema defamation case back in court — News24",
    "Rwanda ranked eighth globally for projected 2026 growth — Taarifa",
    "ECCAS confirms Rwanda's departure from the regional bloc — RFI",
    "Guinea-Bissau's military rulers postpone elections to Nov 2028 — Today News Africa",
    "Palmeiras beat Estudiantes 1-0 for a fourth Copa Libertadores — One Turn",
    "Alavés stun Real Madrid 2-1; Bellingham sent off for diving — One Turn",
    "Ireland beat Australia 38-14 in the Nations Championship finale — One Turn",
    "Ilia Malinin wins the NHK Trophy in Tokyo despite an early error — One Turn",
    "Canada's Eli Bouchard takes big air gold in Innsbruck — One Turn",
    "Kabayel stops Hysa in round two to keep the WBC heavyweight belt — One Turn",
    "Matildas beat Colombia 3-1 in a Canberra friendly — One Turn",
    "Dončić scores 53 as the Lakers beat the Blazers 124-118 — Briefpixel",
    "US women qualify for the 2027 World Cup, 8-0 over El Salvador — Briefpixel",
    "Georgia rout Georgia Tech 63-0 for a ninth straight rivalry win — Briefpixel",
    "USC beat UCLA 45-10 as Jordan runs in three touchdowns — Briefpixel",
    "Son scores twice as LAFC beat St. Louis 4-1 in the MLS playoffs — Briefpixel",
    "Men rally in Vienna against violence toward women — One Turn",
    "First hippo born at Longleat in more than 40 years — One Turn",
    "Japan's births rise for the first time in 11 years — One Turn",
]

DATE_CHECK = [
    ("US Black Friday online sales: record $13.1B", "FRI 27 NOV"),
    ("Myanmar school airstrike kills 30+", "SAT 28 NOV"),
    ("Brentford thrash Man United 4-0", "SAT 28 NOV"),
    ("South Africa beat Australia by 176 runs, series 2-1", "SAT 28 NOV"),
    ("France's marches draw 44,500", "SAT 28 NOV"),
    ("Norway court voids 3 North Sea oil approvals", "FRI 13 NOV"),
    ("Nvidia chief Jensen Huang resigns", "WED 11 NOV"),
    ("SA local elections: ANC 30.8%", "WED 4 NOV"),
]

FOOTER = ("CHIPS — OFFICIAL: an authority's own word · CONFIRMED: 2+ outlets · "
          "REPORTED: witnesses or one outlet · CLAIM: one side, unverified · "
          "≈ approximate time · All art drawn in code; no photographs")
