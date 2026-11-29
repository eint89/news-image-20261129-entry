# Story data for the news-image-20261129 entry — "THE WORLD IN ONE DAY —
# NIGHT EDITION", refreshed late on Sunday 29 November 2026.
#
# Every story below was re-derived from wire copy published on the day
# (BBC, Reuters, France 24, The Guardian, Al Jazeera, CBS and wire-fed
# roundups), cross-checked across at least two outlets where the item
# carries numbers. One file holds all of the day's stories; the renderer
# in build_image.py draws only from here, so the picture is fixed.

DATE_LINE = "Sunday 29 November 2026"
COUNTS_LINE = "52 STORIES · 21 SCENES · 7 REGIONS · 11 FIELDS"
DEK = "Spain decides, Hormuz burns, and a school blast in Kunar — the whole of Sunday, drawn on one page."

TIMELINE = [
    ("08:00", "Polls open across Spain"),
    ("11:29", "Blast near Kunar school — 10 dead"),
    ("12:00", "Iran: tankers hit mines in Hormuz"),
    ("13:39", "Russia claims 1,246 drones downed"),
    ("15:00", "Rial passes 3M to the dollar"),
]

DAY_NUMBERS = [
    ("1,246", "UKRAINIAN DRONES\nRUSSIA SAYS DOWNED"),
    ("110", "WOUNDED AT KUNAR\n10 STUDENTS DEAD"),
    ("3M", "RIALS TO ONE DOLLAR\nA RECORD IN TEHRAN"),
    ("189", "PP + VOX SEATS IN\nTHE FINAL FORECAST"),
    ("60+", "DEAD IN MYANMAR\nAIRSTRIKES"),
]

HERO = {
    "scene": "spain",
    "n": 1,
    "chip": "ELECTION DAY",
    "kicker": "MADRID · SNAP GENERAL ELECTION",
    "headline": "Spain votes in a snap election with the far right in reach of power",
    "facts": [
        "Spaniards elect all **350 deputies** and **209 senators** after Sánchez's housing plans fell",
        "Final forecast: **PP 125, PSOE 115, Vox 64** — the right on **189**, past the 176 line",
        "Vox has **never held national office**; a PP deal puts it in government for the first time",
    ],
    "viz_title": "SEAT FORECAST — CONGRESS, 350 SEATS",
    "foot": "median of 20,000 simulations · 46 polls",
    "viz": [
        ("PP", 125, "30.5%"),
        ("PSOE", 115, "28.9%"),
        ("VOX", 64, "18.6%"),
        ("OTHERS", 46, "22.0%"),
    ],
    "caption": "Polls close at 20:00 CET — the count that decides eight years of Socialist rule starts tonight.",
}

PINS = [
    (1, "Madrid", -3.7, 40.4),
    (2, "Kyiv", 30.5, 50.4),
    (3, "Hormuz", 56.3, 26.5),
    (4, "Asadabad", 71.2, 34.9),
    (5, "Mobye", 94.9, 21.8),
    (6, "Riyadh", 46.7, 24.6),
    (7, "Jerusalem", 35.2, 31.8),
    (8, "London", -0.1, 51.5),
    (9, "Tehran", 51.4, 35.7),
    (10, "Taipei", 121.0, 25.0),
    (11, "San Francisco", -122.4, 37.8),
    (12, "Benghazi", 20.1, 32.1),
    (13, "Siguatepeque", -87.9, 14.6),
    (14, "Guayaquil", -79.9, -2.2),
    (15, "Entebbe", 32.5, 0.05),
    (16, "The Hague", 4.5, 52.1),
    (17, "Melbourne", 144.9, -37.8),
    (18, "Gaza", 34.3, 31.4),
    (19, "Lakenheath", 0.55, 52.4),
    (21, "Hong Kong", 114.2, 22.3),
]

PANELS = [
    {
        "scene": "kyiv", "n": 2, "chip": "REPORTED",
        "kicker": "KYIV · DRONE WAR",
        "headline": "Russia claims 1,246 drones downed in a night",
        "facts": [
            "Russian strikes **kill at least 10** across Ukraine in the same hours",
            "Zelenskyy offers to **stop at the front line** to open talks",
        ],
        "foot": "Among the highest drone counts of the war",
    },
    {
        "scene": "ship", "n": 3, "chip": "CLAIM",
        "kicker": "STRAIT OF HORMUZ · IRAN",
        "headline": "Iran says two tankers hit mines in Hormuz",
        "facts": [
            "One tanker **caught fire** in a prohibited area, Guards say",
            "US says it **disabled a ship** breaching its port blockade",
        ],
        "foot": "The strait carries a large share of world oil",
    },
    {
        "scene": "hunger", "n": 4, "chip": "CONFIRMED",
        "kicker": "ASADABAD · AFGHANISTAN",
        "headline": "Blast near school kills 10 students",
        "facts": [
            "**110 wounded** as mining explosives at a depot blew up",
            "Interior ministry blames **carelessness** at the depot",
        ],
        "foot": "Most of the victims were children",
    },
    {
        "scene": "kyiv", "n": 5, "chip": "REPORTED",
        "kicker": "MOBYE · MYANMAR",
        "headline": "Airstrikes kill 60+, wedding among targets",
        "facts": [
            "Four strikes in **three days** hit a wedding venue and a market",
            "Figures from **witnesses** and the opposition NUG",
        ],
        "foot": "Civilians bear the toll of the civil war",
    },
    {
        "scene": "ship", "n": 6, "chip": "OFFICIAL",
        "kicker": "RIYADH · SAUDI ARABIA",
        "headline": "Pakistan sends troops to Saudi Arabia",
        "facts": [
            "Coalition **intercepted Houthi missiles** aimed at Riyadh",
            "Deployment follows a **mutual defense pact** with Riyadh",
        ],
        "foot": "Numbers and duration not disclosed",
    },
    {
        "scene": "nz", "n": 7, "chip": "CONFIRMED",
        "kicker": "JERUSALEM · ISRAEL",
        "headline": "Netanyahu, Eisenkot meet on rotation offer",
        "facts": [
            "Netanyahu offers to let **Eisenkot serve first** as PM",
            "Form-a-government deadline expires **in about a week**",
        ],
        "foot": "October's election produced no clear winner",
    },
    {
        "scene": "cyber", "n": 8, "chip": "OFFICIAL",
        "kicker": "LONDON · UNITED KINGDOM",
        "headline": "Welfare department hit by cyberattack",
        "facts": [
            "DWP **pulled systems offline**; benefits still down",
            "**No evidence** personal data was compromised, it says",
        ],
        "foot": "Britain's biggest-spending department",
    },
    {
        "scene": "starlink", "n": 9, "chip": "REPORTED",
        "kicker": "TEHRAN · IRAN",
        "headline": "Report: Iran used Starlink in US attacks",
        "facts": [
            "Washington Post: Starlink used in **March attacks** on US forces",
            "Musk reportedly **enraged** by two unauthorized uses",
        ],
        "foot": "No response from SpaceX or Iran",
    },
    {
        "scene": "taiwan", "n": 10, "chip": "CONFIRMED",
        "kicker": "TAIPEI · TAIWAN",
        "headline": "DPP gains in local vote; KMT holds Taipei",
        "facts": [
            "Ruling DPP **nearly doubled** the areas it controls",
            "Beijing: reunification **cannot be stopped**",
        ],
        "foot": "Voters also ended the nuclear-free policy",
    },
    {
        "scene": "court", "n": 11, "chip": "CONFIRMED",
        "kicker": "SAN FRANCISCO · UNITED STATES",
        "headline": "OpenAI countersues Apple on trade secrets",
        "facts": [
            "OpenAI says Apple **took secrets** via a former employee",
            "Apple sued OpenAI on **similar claims** months ago",
        ],
        "foot": "A fight between two AI giants escalates",
    },
    {
        "scene": "ship", "n": 12, "chip": "CONFIRMED",
        "kicker": "BENGHAZI · LIBYA",
        "headline": "Italy warns Kyiv as Russian ship sunk",
        "facts": [
            "Ukrainian drones **sank a warship** in Benghazi port",
            "Meloni warns the war must not **spill into the Med**",
        ],
        "foot": "Zelenskyy: Libya's people were not targeted",
    },
    {
        "scene": "bus", "n": 13, "chip": "CONFIRMED",
        "kicker": "SIGUATEPEQUE · HONDURAS",
        "headline": "Bus plunges into abyss, nine dead",
        "facts": [
            "Bus hit another vehicle and **fell near Siguatepeque**",
            "**28 hurt** on the mountain road",
        ],
        "foot": "Another toll on the region's mountain roads",
    },
    {
        "scene": "greenpower", "n": 14, "chip": "CONFIRMED",
        "kicker": "GUAYAQUIL · ECUADOR",
        "headline": "El Niño floods batter Peru and Ecuador",
        "facts": [
            "**34 dead in Ecuador** since late August as rivers burst",
            "Hundreds forced from homes; **more rain forecast**",
        ],
        "foot": "Floods disrupt local election preparations",
    },
    {
        "scene": "robot", "n": 15, "chip": "CONFIRMED",
        "kicker": "ENTEBBE · UGANDA",
        "headline": "First African mRNA Ebola vaccine trial",
        "facts": [
            "Trial targets **Bundibugyo Ebola**, with **Moderna**",
            "No licensed vaccine exists for **this strain**",
        ],
        "foot": "Uganda Virus Research Institute leads",
    },
    {
        "scene": "court", "n": 16, "chip": "CONFIRMED",
        "kicker": "THE HAGUE · NETHERLANDS",
        "headline": "Duterte's ICC trial opens at The Hague",
        "facts": [
            "Ex-president, **81**, faces crimes-against-humanity charges",
            "Drug war under Duterte **killed thousands**",
        ],
        "foot": "A rare trial of a former head of state",
    },
    {
        "scene": "vote", "n": 17, "chip": "CONFIRMED",
        "kicker": "MELBOURNE · AUSTRALIA",
        "headline": "Labor loses Victoria; Wilson first woman premier",
        "facts": [
            "Labor **loses the state** in the count",
            "Wilson becomes Victoria's **first woman premier**",
        ],
        "foot": "A state government falls in the night count",
    },
    {
        "scene": "aid", "n": 18, "chip": "CONFIRMED",
        "kicker": "GAZA · AID WORKERS",
        "headline": "Strike kills two MSF staff in Gaza",
        "facts": [
            "**Two MSF staff killed** in the strike",
            "The **UN condemns** the attack",
        ],
        "foot": "Aid workers keep paying the war's toll",
    },
    {
        "scene": "drone", "n": 19, "chip": "REPORTED",
        "kicker": "LAKENHEATH · UNITED KINGDOM",
        "headline": "US forces repel drones at RAF Lakenheath",
        "facts": [
            "US forces **repel a drone incursion** at the base",
            "RAF Lakenheath hosts **US air units** in England",
        ],
        "foot": "Drone incursions over bases are rising",
    },
    {
        "scene": "bank", "n": 20, "chip": "OFFICIAL",
        "kicker": "UNITED STATES · BANKING",
        "headline": "Regulators shut United Fidelity Bank",
        "facts": [
            "Regulators **close United Fidelity Bank**",
            "The failed bank held **$5.9B in assets**",
        ],
        "foot": "Another mid-size lender goes under",
    },
    {
        "scene": "hongkong", "n": 21, "chip": "OFFICIAL",
        "kicker": "HONG KONG · SAFETY",
        "headline": "Citywide building checks after fires",
        "facts": [
            "Hong Kong plans **citywide checks** after fires",
            "Checks follow **recent fires** across the city",
        ],
        "foot": "Safety sweep follows a run of blazes",
    },
]

ALSO_ON = [
    "Settlers burn 30 cars in West Bank; journalist hit",
    "Tribunal rejects Argentina Falklands oil bid, 18-3",
    "Magnitude 6.7 earthquake strikes Kamchatka",
    "Tirana protests turn violent; 30 injured",
    "Tens of thousands rally in Tbilisi for EU path",
    "Swiss vote on easing weapons export rules",
    "S&P turns France's A+ outlook negative",
    "Dangote refinery plans $47B Lagos listing",
    "Measles deaths hit a historic low, WHO says",
    "Europe weighs €10B human spaceflight program",
    "Japan births rise for first time in 11 years",
    "Eight countries urge Palestinian elections",
    "Costa Rica bars UN rapporteur; she lands in Mexico",
    "Belgium halts Google data center over permit",
    "Saudi Arabia reshapes Vision 2030 spending",
    "Binance hack blamed on North Korea",
    "Hackers reach US Air Force cloud platform",
    "Nvidia Blackwell chips found at Chinese site",
    "Iran warns Iraq over US-backed crossing limits",
    "Brent down 21% in a month as OPEC+ talks loom",
    "Boy rescued from 30m borehole in Indonesia",
    "Two vessels collide off Incheon; rescue ordered",
    "Gunmen seize ship off Yemen's Balhaf, then leave",
    "Estonia closes last Russia bus link on Dec 1",
    "Signs Kim Jong Un may visit China in December",
    "Mashaba becomes Johannesburg mayor in ANC deal",
    "Laos graduates from UN least-developed list",
    "Palmeiras win fourth Copa Libertadores title",
    "Brentford rout Manchester United 4-0 at home",
    "Beach Boys co-founder Mike Love dies at 85",
    "Russell takes pole for the Qatar Grand Prix",
]

DATE_CHECK = [
    ("M5.0 quake near Los Angeles", "SAT 28 NOV"),
    ("Spain's day of reflection", "SAT 28 NOV"),
    ("US Black Friday", "FRI 27 NOV"),
    ("US Thanksgiving", "THU 26 NOV"),
    ("US high court December sitting", "MON 30 NOV"),
]

FOOTER = "SOURCES: BBC · REUTERS · FRANCE 24 · THE GUARDIAN · AL JAZEERA · CBS — EVERY STORY CROSS-CHECKED · DRAWN IN CODE, NO PHOTOS"
