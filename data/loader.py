from models.player import Player
from engine.constants import VET_MINIMUM

REAL_VETERANS = [
    ("Chris Paul",        VET_MINIMUM, "SECONDARY_PLAYMAKER", 75),
    ("Kyle Lowry",        VET_MINIMUM, "SECONDARY_PLAYMAKER", 72),
    ("Nicolas Batum",     VET_MINIMUM, "3_AND_D",             71),
    ("Robert Covington",  VET_MINIMUM, "3_AND_D",             70),
    ("Bismack Biyombo",   VET_MINIMUM, "RIM_PROTECTOR",       68),
    ("JaVale McGee",      VET_MINIMUM, "VERTICAL_SPACER",     68),
    ("Patty Mills",       VET_MINIMUM, "SECONDARY_PLAYMAKER", 67),
    ("Danny Green",       VET_MINIMUM, "3_AND_D",             65),
    ("Andre Iguodala",    VET_MINIMUM, "3_AND_D",             64),
    ("Thaddeus Young",    VET_MINIMUM, "VERTICAL_SPACER",     66),
]

def get_team_core(team_name: str):
    teams = {
        "Philadelphia 76ers": {
            "anchor": Player("Tyrese Maxey", 40_800_000, "HIGH_USAGE_ANCHOR", 92, is_anchor=True),
            "core": [
                Player("Joel Embiid",   59_000_000, "RIM_PROTECTOR",       96),
                Player("Paul George",   54_500_000, "3_AND_D",             89),
                Player("VJ Edgecombe", 11_700_000, "TWO_WAY_HYBRID",       82),
            ],
            "tradable_assets": ["2028 1st Round Pick", "2029 Pick Swap", "Caleb Martin"],
        },
        "San Antonio Spurs": {
            "anchor": Player("Victor Wembanyama", 15_000_000, "RIM_PROTECTOR", 98, is_anchor=True),
            "core": [
                Player("Devin Vassell",   27_000_000, "3_AND_D",             85),
                Player("Stephon Castle",   9_000_000, "SECONDARY_PLAYMAKER", 81),
                Player("Jeremy Sochan",    7_000_000, "TWO_WAY_HYBRID",      79),
            ],
            "tradable_assets": ["Keldon Johnson", "2027 ATL 1st Round Pick", "Zach Collins"],
        },
        "Dallas Mavericks": {
            "anchor": Player("Luka Doncic", 48_000_000, "HIGH_USAGE_ANCHOR", 99, is_anchor=True),
            "core": [
                Player("Kyrie Irving",      41_000_000, "SECONDARY_PLAYMAKER", 93),
                Player("Dereck Lively II",   6_000_000, "VERTICAL_SPACER",     86),
                Player("P.J. Washington",   16_000_000, "3_AND_D",             82),
            ],
            "tradable_assets": ["Daniel Gafford", "Maxi Kleber", "2031 1st Round Pick"],
        },
        "LA Lakers": {
            "anchor": Player("LeBron James", 50_000_000, "HIGH_USAGE_ANCHOR", 94, is_anchor=True),
            "core": [
                Player("Anthony Davis",   43_000_000, "RIM_PROTECTOR",       95),
                Player("Austin Reaves",   14_000_000, "SECONDARY_PLAYMAKER", 84),
                Player("Rui Hachimura",   18_000_000, "TWO_WAY_HYBRID",      80),
            ],
            "tradable_assets": ["D'Angelo Russell", "Jarred Vanderbilt", "2029 1st Round Pick"],
        },
    }
    return teams.get(team_name, None)

def get_free_agent_pool():
    trade_targets = [
        ("Alex Caruso",          12_000_000, "3_AND_D",             84, "OKC Thunder"),
        ("Herb Jones",           15_000_000, "3_AND_D",             83, "New Orleans Pelicans"),
        ("Naz Reid",             14_000_000, "VERTICAL_SPACER",     82, "Minnesota Timberwolves"),
        ("Gary Payton II",        9_000_000, "3_AND_D",             78, "Golden State Warriors"),
        ("T.J. McConnell",       10_000_000, "SECONDARY_PLAYMAKER", 77, "Indiana Pacers"),
        ("Dorian Finney-Smith",  13_000_000, "3_AND_D",             79, "Brooklyn Nets"),
        ("Isaiah Hartenstein",   18_000_000, "RIM_PROTECTOR",       81, "OKC Thunder"),
        ("Corey Kispert",         8_000_000, "3_AND_D",             76, "Washington Wizards"),
    ]

    pool = []
    for name, salary, arch, impact, partner in trade_targets:
        p = Player(name, salary, arch, impact)
        p.partner_team = partner
        pool.append(p)

    for name, salary, arch, impact in REAL_VETERANS:
        p = Player(name, salary, arch, impact)
        p.partner_team = "Free Agent"
        pool.append(p)

    return pool
