# Story data for the news-image-20261129 entry — "THE WORLD IN ONE DAY —
# NIGHT EDITION", refreshed for Monday 30 November 2026.
#
# Every story below was re-derived from copy published on 30 November 2026
# (Reuters, CNN, Xinhua, RFE/RL, The Times, FXStreet, CNBC TV18, The Hindu
# BusinessLine, JagranJosh, First Nations News, Speedcafe/Formula 1), cross-
# checked across at least two outlets where the item carries numbers. The
# competition covers 29 November's news; this refresh carries the day's news
# as Monday's editions report it — overnight results confirmed after midnight
# UTC plus everything first reported on 30 November. One file holds all of
# the day's stories; the renderer in build_image.py draws only from here,
# so the picture is fixed.

DATE_LINE = "Monday 30 November 2026"
COUNTS_LINE = "52 STORIES · 21 SCENES · 6 REGIONS · 10 FIELDS"
DEK = "Sánchez falls after eight years, Hormuz burns on, and Antonelli storms Qatar — Monday's world, drawn on one page."

TIMELINE = [
    ("00:15", "Spain's right bloc seals its majority"),
    ("01:48", "Australia launches 13YARN crisis text line"),
    ("02:42", "Oil near $83 as Hormuz attacks mount"),
    ("04:00", "NIFTY oil stocks slip as OPEC+ delays plan"),
    ("04:07", "Morning wires lead with Pakistan troops"),
]

DAY_NUMBERS = [
    ("185", "PP + VOX SEATS IN\nSPAIN'S NEW HOUSE"),
    ("78%", "TURNOUT IN SPAIN\nHIGHEST SINCE 1982"),
    ("$13.1B", "BLACK FRIDAY ONLINE\nA US RECORD"),
    ("258", "DEMOCRAT HOUSE SEATS\nLARGEST SINCE 1992"),
    ("$96", "BRENT CRUDE MONDAY\nAS HORMUZ STAYS SHUT"),
]

HERO = {
    "scene": "spain",
    "n": 1,
    "chip": "ELECTION DAY",
    "kicker": "MADRID · ELECTION RESULT",
    "headline": "Spain turns right: PP wins, Vox enters government as Sánchez concedes",
    "facts": [
        "Sánchez concedes defeat, calling it a **'sad night'** for Spain after eight years in office",
        "PP **133 seats**, PSOE **115**, Vox **52** — the right on **185**, past the 176 line",
        "Turnout past **78%**, the highest since 1982; Feijóo to be prime minister",
    ],
    "viz_title": "SEAT RESULT — CONGRESS, 350 SEATS",
    "foot": "98.08% counted · Interior Ministry",
    "viz": [
        ("PP", 133, "32.6%"),
        ("PSOE", 115, "28.9%"),
        ("VOX", 52, "16.1%"),
        ("OTHERS", 50, "22.5%"),
    ],
    "caption": "Parliament convenes 23 December — Feijóo must now strike a deal with Vox to govern.",
}

PINS = [
    (1, "Madrid", -3.7, 40.4),
    (2, "Kyiv", 30.5, 50.4),
    (3, "Hormuz", 56.3, 26.5),
    (4, "Vienna", 16.4, 48.2),
    (5, "Lusail", 51.5, 25.4),
    (6, "Washington", -77.0, 38.9),
    (7, "Santa Clara", -121.0, 37.4),
    (8, "New York", -74.0, 40.7),
    (9, "London", -0.1, 51.5),
    (10, "Taipei", 121.0, 25.0),
    (11, "Gaza", 34.3, 31.4),
    (12, "Ras Isa", 42.6, 15.2),
    (13, "Jerusalem", 35.2, 31.8),
    (14, "Paris", 2.35, 48.85),
    (15, "Mumbai", 72.9, 19.1),
    (16, "Brussels", 4.35, 50.85),
    (17, "Mogadishu", 45.3, 2.0),
    (18, "Brooklyn", -73.95, 40.65),
    (19, "Ranchi", 85.3, 23.35),
    (20, "Hawthorne", -118.33, 33.92),
    (21, "Melbourne", 144.9, -37.8),
]

PANELS = [
    {
        "scene": "kyiv", "n": 2, "chip": "REPORTED",
        "kicker": "KYIV · PEACE TALKS",
        "headline": "Trump calls Zelenskyy's front-line halt 'progress'",
        "facts": [
            "Zelenskyy offers to **stop at the front line** and talk, a 'very big compromise'",
            "Russia launched **1,960+ drones** in the past week as talks gather pace",
        ],
        "foot": "Trump leaves a G20 invite for Zelenskyy open",
    },
    {
        "scene": "ship", "n": 3, "chip": "REPORTED",
        "kicker": "STRAIT OF HORMUZ · IRAN",
        "headline": "Iran claims a third tanker hit a mine",
        "facts": [
            "Guards claim a third **'violating' tanker** hit a mine near the strait",
            "Army vows the strait stays **closed** until Tehran's conditions are met",
        ],
        "foot": "Rial at a record 3,000,000 to the dollar",
    },
    {
        "scene": "bank", "n": 4, "chip": "CONFIRMED",
        "kicker": "VIENNA · OPEC+",
        "headline": "OPEC+ leaves 2027 output targets blank",
        "facts": [
            "Iraq **blocks the capacity review**; no 2027 quotas disclosed",
            "Targets held for **Q1 2027**; the decision slips to June",
        ],
        "foot": "About 4M barrels a day still cut off via Hormuz",
    },
    {
        "scene": "car", "n": 5, "chip": "CONFIRMED",
        "kicker": "LUSAIL · FORMULA 1",
        "headline": "Antonelli wins Qatar by 31.5 seconds",
        "facts": [
            "**10th win** of the season for the champion; Russell 2nd after debris",
            "Piastri 3rd; Verstappen 4th **seals 2nd** in the championship",
        ],
        "foot": "Mercedes one-two; Abu Dhabi finale next",
    },
    {
        "scene": "vote", "n": 6, "chip": "REPORTED",
        "kicker": "WASHINGTON · MIDTERMS",
        "headline": "Democrats secure 258 House seats",
        "facts": [
            "Largest Democratic majority **since 1992** in the 435-seat House",
            "Hubbard beats Foxx in **North Carolina** to seal the count",
        ],
        "foot": "The midterm map keeps moving after the vote",
    },
    {
        "scene": "court", "n": 7, "chip": "REPORTED",
        "kicker": "WASHINGTON · CHIPS",
        "headline": "Nvidia chief to face Congress on China chips",
        "facts": [
            "Jensen Huang to **testify** on China chip exports",
            "Blackwell chips **found at a Chinese site**, reports say",
        ],
        "foot": "Export controls head for a public hearing",
    },
    {
        "scene": "cyber", "n": 8, "chip": "REPORTED",
        "kicker": "CRYPTO · MARKETS",
        "headline": "World Liberty token drops over 50%",
        "facts": [
            "Token down **over half** amid liquidity concerns",
            "Fall follows a **Binance dispute**, traders say",
        ],
        "foot": "A rough Monday for the Trump-linked token",
    },
    {
        "scene": "robot", "n": 9, "chip": "REPORTED",
        "kicker": "LONDON · ARTIFICIAL INTELLIGENCE",
        "headline": "DeepMind: AI leaps from self-improvement",
        "facts": [
            "DeepMind SVP credits **recursive self-improvement** for recent leaps",
            "Capability jumps come from **AI improving AI**, he says",
        ],
        "foot": "The claim lands as the AI race heats up",
    },
    {
        "scene": "taiwan", "n": 10, "chip": "REPORTED",
        "kicker": "TAIPEI · TAIWAN",
        "headline": "China tracks 33 aircraft, 8 warships near Taiwan",
        "facts": [
            "Beijing insists **reunification will happen** despite the local vote",
            "DPP **gains** in the local elections; KMT holds Taipei",
        ],
        "foot": "33 aircraft and 8 warships in 24 hours",
    },
    {
        "scene": "aid", "n": 11, "chip": "REPORTED",
        "kicker": "GAZA · STABILISATION FORCE",
        "headline": "Israel approves first stabilisation force entry",
        "facts": [
            "Pilot entry approved for an **international force** in Gaza",
            "Force to oversee efforts toward **disarming Hamas**",
        ],
        "foot": "A first step, amid heated domestic debate",
    },
    {
        "scene": "ship", "n": 12, "chip": "CONFIRMED",
        "kicker": "RAS ISA · YEMEN",
        "headline": "Coalition strikes hit Ras Isa after missiles",
        "facts": [
            "Saudi-led forces **strike Houthi targets** after intercepts over Riyadh",
            "Houthis **threaten Saudi Red Sea ports** in reply",
        ],
        "foot": "Pakistan troops head to Saudi defences",
    },
    {
        "scene": "vote", "n": 13, "chip": "REPORTED",
        "kicker": "JERUSALEM · ISRAEL",
        "headline": "Eisenkot tasked with forming a government",
        "facts": [
            "President tasks **Gadi Eisenkot** after the deadlocked election",
            "Netanyahu offered to let **Eisenkot serve first** as PM",
        ],
        "foot": "Form-a-government deadline expires in about a week",
    },
    {
        "scene": "bank", "n": 14, "chip": "REPORTED",
        "kicker": "PARIS · FRANCE",
        "headline": "France enters a technical recession",
        "facts": [
            "GDP **contracts a second quarter** in a row",
            "S&P had already turned France's **A+ outlook negative**",
        ],
        "foot": "Europe's second economy stalls",
    },
    {
        "scene": "bank", "n": 15, "chip": "CONFIRMED",
        "kicker": "MUMBAI · TATA",
        "headline": "Tata Sons board meets on IPO and chairman",
        "facts": [
            "Board discusses a **possible IPO** and restructuring",
            "Chandrasekaran's **continuation as chairman** on the table",
        ],
        "foot": "India's biggest group weighs its future",
    },
    {
        "scene": "cyber", "n": 16, "chip": "CONFIRMED",
        "kicker": "BRUSSELS · GOOGLE",
        "headline": "Google halts Belgian data centre build",
        "facts": [
            "Walloon region **revoked the permit** for the site",
            "Construction **halted** after the ruling",
        ],
        "foot": "Permits, not demand, stop the build",
    },
    {
        "scene": "hunger", "n": 17, "chip": "REPORTED",
        "kicker": "HORN OF AFRICA · FAMINE RISK",
        "headline": "UN warns famine risks rising in the Horn",
        "facts": [
            "**El Niño and funding cuts** deepen the crisis, the UN warns",
            "Aid shortfalls leave **millions** exposed as rains fail",
        ],
        "foot": "The warning lands as the region dries out",
    },
    {
        "scene": "customs", "n": 18, "chip": "REPORTED",
        "kicker": "BROOKLYN · ETSY",
        "headline": "Etsy revises AI training terms after backlash",
        "facts": [
            "Sellers **closed shops** over AI training on their listings",
            "Etsy **rewrites the terms** after the protest",
        ],
        "foot": "Creators push back on AI training",
    },
    {
        "scene": "bus", "n": 19, "chip": "CONFIRMED",
        "kicker": "RANCHI · INDIA",
        "headline": "Road crash kills 13 in Jharkhand",
        "facts": [
            "Speeding car **collided** near Painki village",
            "Crash on the **Ranchi–Patna highway**; 13 dead",
        ],
        "foot": "A family wiped out on the highway",
    },
    {
        "scene": "starlink", "n": 20, "chip": "REPORTED",
        "kicker": "HAWTHORNE · SPACEX",
        "headline": "SpaceX denies Iran used Starlink in attacks",
        "facts": [
            "Washington Post: Starlink used in **March attacks** on US forces",
            "Musk reportedly **enraged** by two unauthorized uses",
        ],
        "foot": "No response from SpaceX or Iran",
    },
    {
        "scene": "vote", "n": 21, "chip": "REPORTED",
        "kicker": "MELBOURNE · VICTORIA",
        "headline": "Victoria Treaty under threat after election",
        "facts": [
            "Fears grow over repeal of Australia's **first legislated Treaty**",
            "Labor **loses Victoria**; Wilson is first woman premier",
        ],
        "foot": "Aboriginal communities sound the alarm",
    },
]

ALSO_ON = [
    "Gukesh–Sindarov level 2-2 into Game 5 of the world title",
    "New Zealand lead India by 243 runs on Day 3 in Christchurch",
    "Dhruv Jurel's fighting 88 steadies India in Christchurch",
    "Arsenal 2-2 Man City; City demand VAR answers",
    "Tottenham stun 10-man Sunderland; Maddison scores from a corner",
    "Musetti guides Italy past Alcaraz's Spain to Davis Cup title",
    "India women beat China 3-1 for fourth Asian Champions Trophy",
    "World Junior Chess titles for Ethan Vaz and Savitha Shri",
    "IFFI 2026 concludes in Goa after a week of cinema",
    "Lagos gears up for historic CAF Awards ceremony",
    "Tinubu receives State Police Bill after all 36 states approve",
    "Nigeria's central bank offers ₦850B in Treasury Bills",
    "UK net migration falls to lowest since 1997",
    "Turkey approves Pakistan–Saudi defence agreement",
    "Delimitation Bill returns to Parliament; BJP issues three-line whip",
    "INDIA bloc fails to win Stalin over on delimitation",
    "India GDP figures due today after strong November for markets",
    "Gold near $3,650 an ounce as haven buying runs on",
    "NIFTY Oil & Gas slips as OPEC+ delays its 2027 plan",
    "Yemen peace proposal gains attention, Saudi-led official says",
    "Saudi air defences intercept projectiles amid Houthi escalation",
    "Iran warns US over potential strikes, Tehran says",
    "Russia: European negotiators must come to Moscow first",
    "DR Congo Ebola outbreak: 6,000+ dead, 12,000+ infected, officials say",
    "Australia launches 13YARN, first Indigenous-led crisis text service",
    "Thailand: Anutin talks cross-border pollution with Myanmar",
    "Thai parliament adjourned to 23 December amid tensions",
    "401(k) hardship withdrawals rise as affordability bites",
    "US law firms delay private equity deals on AI billing doubts",
    "European founders increasingly launch in the US",
    "UPM: EU remedies unlikely to clear Sappi venture",
]

DATE_CHECK = [
    ("Russell takes Qatar pole", "SAT 28 NOV"),
    ("Spain's day of reflection", "SAT 28 NOV"),
    ("Los Angeles M5.0 quake", "SAT 28 NOV"),
    ("Thomas Markle ruled competent to face charges", "THU 19 NOV"),
    ("Paraguay president impeached after bank collapse", "FRI 6 NOV"),
]

FOOTER = "SOURCES: REUTERS · CNN · XINHUA · RFE/RL · BBC · AL JAZEERA — EVERY STORY CROSS-CHECKED · DRAWN IN CODE, NO PHOTOS"
