"""Contest results used for the 2027 predictions.

Each entry is one judged event: (contest, decimal date, weight, grade, event, placed order, unplaced).
Bands are stable IDs so a band keeps its identity when it changes grade.
Sources are pipes|drums result reports (NZ Nationals 2023-2026, Square Day 2024-2025,
Victorian Championships, Maclean Gathering and Australian Championships 2026) and the
Pipe Bands NSW Knox 2026 master sheet. Weights: NZ Nationals 1.0, Square Day 0.7,
Australian Championships 0.7, other Australian contests 0.6, single-piping-judge contests 0.5.
"""

E = []


def ev(contest, t, w, grade, event, order, unplaced=()):
    E.append(dict(contest=contest, t=t, w=w, grade=grade, event=event, order=list(order), unplaced=list(unplaced)))


# ---------------- NZ Nationals 2023 (Christchurch, March) ----------------
c, t, w = "NZ Nationals 2023", 2023.2, 1.0
ev(c, t, w, "G1", "MED", ["CCS1", "AD1", "MAN1", "NZP", "INV1"])
ev(c, t, w, "G1", "MSR", ["CCS1", "MAN1", "AD1", "INV1", "NZP"])
ev(c, t, w, "G2", "MED", ["HAW", "STAC", "WRH", "METRO_G2_2023", "CEL"])
ev(c, t, w, "G2", "MSR", ["HAW", "CEL", "STAC", "WRH", "METRO_G2_2023"])
ev(c, t, w, "G3", "MED", ["TAU", "CCS3", "AD3", "INV2ND", "MAN3", "HB", "NORTH", "APOL"])
ev(c, t, w, "G3", "MSR", ["TAU", "CCS3", "AD3", "INV2ND", "HB", "MAN3", "NORTH", "APOL"])
ev(c, t, w, "4A", "MED", ["HOK", "SCOTCH", "BBOC", "STACB", "HAM", "PAP", "ROT", "CCS4A", "METRO", "WRH4A", "CEL4A", "WAIM"])
ev(c, t, w, "4A", "MSR", ["HAM", "STACB", "SCOTCH", "PAP", "BBOC", "WRH4A", "CEL4A", "HOK", "CCS4A", "ROT", "WAIM", "METRO"])
ev(c, t, w, "4B", "MED", ["SCAN", "HOK4B", "DUN", "INV4B", "JMC", "ASH", "SAILS", "MCALP"])
ev(c, t, w, "4B", "MSR", ["SCAN", "INV4B", "SAILS", "DUN", "JMC", "HOK4B", "ASH", "MCALP"])
ev(c, t, w, "JUV", "ALL", ["STAC_JA", "SCOTCH_J", "INV_JA", "LT", "CCS_J", "STAC_JB", "JMC_J", "INV_JB"])

# ---------------- NZ Nationals 2024 (Auckland, March) ----------------
c, t, w = "NZ Nationals 2024", 2024.2, 1.0
ev(c, t, w, "G1", "MED", ["MAN1", "CCS1", "HAW", "INV1", "AD1"])
ev(c, t, w, "G1", "MSR", ["CCS1", "MAN1", "AD1", "INV1", "HAW"])
ev(c, t, w, "G2", "MED", ["TAU", "STAC", "SABRIS", "CEL", "WRH"])
ev(c, t, w, "G2", "MSR", ["CEL", "SABRIS", "STAC", "TAU", "WRH"])
ev(c, t, w, "G3", "MED", ["CMH", "CCS3", "AD3", "INV2ND", "IPS", "MAN3", "HB", "APOL", "NORTH"])
ev(c, t, w, "G3", "MSR", ["CCS3", "AD3", "CMH", "IPS", "MAN3", "APOL", "INV2ND", "HB", "NORTH"])
ev(c, t, w, "4A", "MED", ["HAM", "METRO", "STACB", "PAP", "HOK", "CCS4A", "ROT", "COW", "WRH4A", "CEL4A"])
ev(c, t, w, "4A", "MSR", ["HAM", "METRO", "HOK", "STACB", "WRH4A", "ROT", "CCS4A", "PAP", "CEL4A", "COW"])
ev(c, t, w, "4B", "ALL", ["SCAN", "CMH2", "DUN", "INV4B", "HOK4B", "SAILS", "FEIL", "ASH", "STKENT", "IPS2", "WRH4B", "RSAF"])
ev(c, t, w, "JUV", "ALL", ["STAC_JA", "INV_JA", "CCS_J", "STAC_JB", "LT", "SCC", "AGS_J", "INV_JB", "STKENT_J", "DUN_J", "WRH_J"])

# ---------------- Square Day 2024 (Palmerston North, December) ----------------
c, t, w = "Square Day 2024", 2024.95, 0.7
ev(c, t, w, "G1", "MED", ["MAN1", "AD1", "INV1"])
ev(c, t, w, "G2", "ALL", ["CEL", "TAU"])
ev(c, t, w, "G3", "MED", ["AD3", "HB", "WRH", "MAN3", "APOL"])

# ---------------- NZ Nationals 2025 (Invercargill, March) ----------------
c, t, w = "NZ Nationals 2025", 2025.2, 1.0
ev(c, t, w, "G1", "MED", ["CCS1", "MAN1", "HAW", "AD1", "INV1", "NZP"])
ev(c, t, w, "G1", "MSR", ["MAN1", "CCS1", "INV1", "AD1", "HAW", "NZP"])
ev(c, t, w, "G2", "MED", ["STAC", "SABRIS", "PBC", "CEL", "TAU"])
ev(c, t, w, "G2", "MSR", ["STAC", "PBC", "CEL", "SABRIS", "TAU"])
ev(c, t, w, "G3", "MED", ["CCS3", "HAM", "AD3", "INV2ND", "MAN3", "HB", "APOL", "WRH", "SSNZ"])
ev(c, t, w, "G3", "MSR", ["HAM", "CCS3", "MAN3", "WRH", "INV2ND", "AD3", "APOL", "HB", "SSNZ"])
ev(c, t, w, "4A", "MED", ["METRO", "HOK", "STACB", "ROT", "CEL4A", "CCS4A", "PAP", "KNOX1", "WRH4A"])
ev(c, t, w, "4A", "MSR", ["METRO", "HOK", "ROT", "CCS4A", "CEL4A", "PAP", "STACB", "WRH4A", "KNOX1"])
ev(c, t, w, "4B", "ALL", ["INV4B", "HAM4B", "SCAN", "DUN", "STAC4B", "QUEEN", "WAIMSS", "ASH", "CEL4B", "HOK4B",
                          "WRH4B", "SAILS", "FEIL", "MCALP", "KNOX2", "KAPITI", "LIND"])
ev(c, t, w, "JUV", "ALL", ["STAC_JA", "INV_JA", "LT", "STAC_JB", "SCC", "CCS_J", "PAP_J", "INV_JB", "WRH_J", "KNOX2_J", "LIND_J"])

# ---------------- Square Day 2025 (Palmerston North, December) ----------------
c, t, w = "Square Day 2025", 2025.95, 0.7
ev(c, t, w, "G1", "MED", ["MAN1", "AD1", "CCS1"])
ev(c, t, w, "G1", "MSR", ["MAN1", "CCS1", "AD1"])
ev(c, t, w, "G2", "MED", ["TAU", "NZP"])
ev(c, t, w, "G2", "MSR", ["TAU", "NZP"])
ev(c, t, w, "G3", "MED", ["HAM", "METRO", "AD3", "WRH", "HB", "MAN3"])
ev(c, t, w, "G3", "MSR", ["HAM", "AD3", "METRO", "WRH", "HB", "MAN3"])
# Grade 4 was one combined 4A/4B contest
ev(c, t, w, "4A", "MED", ["ROT", "PAP", "MAN4", "WRH4A", "COW", "FEIL", "WAIR", "WRH4B"])
ev(c, t, w, "4A", "MSR", ["ROT", "PAP", "WRH4A", "MAN4", "FEIL", "COW", "WRH4B", "WAIR"])
ev(c, t, w, "JUV", "ALL", ["MAN_J", "WRH_J", "PAP_J"])

# ---------------- NZ Nationals 2026 (Inglewood, March) ----------------
c, t, w = "NZ Nationals 2026", 2026.2, 1.0
ev(c, t, w, "G1", "MED", ["CCS1", "AD1", "MAN1"])
ev(c, t, w, "G1", "MSR", ["CCS1", "AD1", "MAN1"])
ev(c, t, w, "G2", "MED", ["EMM", "STAC", "CEL", "INV1", "NZP", "SABRIS", "TAU"])
ev(c, t, w, "G2", "MSR", ["STAC", "EMM", "CEL", "INV1", "NZP", "SABRIS", "TAU"])
ev(c, t, w, "G3", "MED", ["CCS3", "HAM", "METRO", "AD3", "SSNZ", "HB", "WRH", "MAN3"])
ev(c, t, w, "G3", "MSR", ["METRO", "HAM", "CCS3", "AD3", "WRH", "MAN3", "HB", "SSNZ"])
ev(c, t, w, "4A", "MED", ["ROT", "STACB", "HOK", "PAP", "INV2ND", "CCS4A", "EDM", "CANB", "WRH4A", "COW", "SCOTSNZ"])
ev(c, t, w, "4A", "MSR", ["ROT", "STACB", "PAP", "CANB", "EDM", "CCS4A", "INV2ND", "WRH4A", "HOK", "COW", "SCOTSNZ"])
UNPL_4B_2026 = ["NSWP", "WAIR", "VOK", "STRAT", "SSHPB", "HOK4B", "SAILS", "WRH4B", "NSWHL", "NAPIER"]
ev(c, t, w, "4B", "MED", ["MAN4", "CEL4B", "MARL", "SCAN", "INV4B", "FEIL"], UNPL_4B_2026)
ev(c, t, w, "4B", "MSR", ["MAN4", "CEL4B", "MARL", "SCAN", "INV4B", "FEIL"], UNPL_4B_2026)
ev(c, t, w, "JUV", "ALL", ["STAC_JA", "INV_JA", "MAN_J", "STAC_JB", "LT", "WRH_J", "PAP_J", "SCC", "INV_JB",
                           "SCOTSNZ_J", "CCS_J"], ["NAPIER_J"])

# ---------------- Australia 2026 ----------------
c, t, w = "Knox (NSW) 2026", 2026.2, 0.5
ev(c, t, w, "4A", "ALL", ["GMM1", "CANB", "KNOX1", "NSWP"])
ev(c, t, w, "4B", "ALL", ["NSWP", "KNOX2", "GMM2"])

c, t, w = "Victorian Championships 2026", 2026.24, 0.6
ev(c, t, w, "G2", "MED", ["CMH", "MOOR"])
ev(c, t, w, "G2", "MSR", ["MOOR", "CMH"])
ev(c, t, w, "G3", "MED", ["SCOTCH", "OLDSCOTCH", "VICSCOT", "HAILEY1"])
ev(c, t, w, "G3", "MSR", ["OLDSCOTCH", "SCOTCH", "VICSCOT", "HAILEY1"])
ev(c, t, w, "JUV", "MED", ["SCOTCH_J", "HAILEY_J"])
ev(c, t, w, "JUV", "MSR", ["SCOTCH_J", "HAILEY_J"])

c, t, w = "Maclean Gathering 2026", 2026.26, 0.5
ev(c, t, w, "G2", "MED", ["EMM", "PBC", "SABRIS", "CMH"])
ev(c, t, w, "G2", "MSR", ["PBC", "EMM", "SABRIS", "CMH"])
ev(c, t, w, "G3", "MED", ["BBC", "BBOC"])
ev(c, t, w, "G3", "MSR", ["BBC", "BBOC"])
ev(c, t, w, "4A", "MED", ["MOREE", "IPS", "NSWHL4A", "GCT", "QIA"])
ev(c, t, w, "4A", "MSR", ["IPS", "MOREE", "MACL", "NSWHL4A", "GCT", "QIA"])

c, t, w = "Australian Championships 2026", 2026.28, 0.7
ev(c, t, w, "G3", "MED", ["PERTHM", "SCOTS1", "COASTAL", "BBC", "SCOTCH", "HAILEY1"])
ev(c, t, w, "G3", "MSR", ["SCOTS1", "PERTHM", "SCOTCH", "BBC", "COASTAL", "HAILEY1"])
ev(c, t, w, "4A", "MED", ["CMH2", "LION", "PERTHH"])
ev(c, t, w, "4A", "MSR", ["LION", "CMH2", "PERTHH"])
ev(c, t, w, "JUV", "MED", ["BBC_J", "SCOTS1_J", "SCOTCH_J", "HAILEY_J"])
ev(c, t, w, "JUV", "MSR", ["SCOTS1_J", "SCOTCH_J", "BBC_J", "HAILEY_J"])


# ---------------- 2027 entry (as supplied) mapped to IDs ----------------
ENTRY_2027 = {
    "Grade 1": {"Auckland & District": "AD1", "Canterbury Caledonian Society": "CCS1", "Hawthorn (Melbourne)": "HAW",
                "Manawatu Scottish": "MAN1"},
    "Grade 2": {"Celtic (Nelson)": "CEL", "City of Invercargill": "INV1", "City of Tauranga": "TAU",
                "New Zealand Police": "NZP", "Pipeband Club (Sydney)": "PBC", "St Andrew's Brisbane": "SABRIS",
                "St Andrew's College": "STAC"},
    "Grade 3": {"Auckland & District": "AD3", "Auckland Police": "APOL", "Brisbane Boys College": "BBC",
                "Brisbane Boys Old Collegians": "BBOC", "Canterbury Caledonian Society": "CCS3",
                "City of Rotorua": "ROT", "Hamilton Caledonian": "HAM", "Hawkes Bay Caledonian": "HB",
                "Metro Scottish": "METRO", "Scotch College (Melbourne)": "SCOTCH", "Scottish Society": "SSNZ",
                "Wellington Red Hackle": "WRH"},
    "Grade 4A": {"Canterbury Caledonian Society": "CCS4A", "City of Auckland": "COA", "City of Invercargill": "INV2ND",
                 "City of Wellington": "COW", "Manawatu Scottish": "MAN4", "New South Wales Police": "NSWP",
                 "Papakura": "PAP", "St Andrew's College": "STACB", "Wellington Red Hackle": "WRH4A"},
    "Grade 4B": {"Ashburton Scottish Society": "ASH", "Bay of Plenty": "BOP", "Celtic (Nelson)": "CEL4B",
                 "City of Dunedin": "DUN", "City of Invercargill": "INV4B", "City of New Plymouth": "NPL",
                 "City of Sails": "SAILS", "Feilding": "FEIL", "Hamilton Caledonian": "HAM4B", "Hawera": "HAWERA",
                 "Kapiti Coast": "KAPITI", "Malborough": "MARL", "Papakura": "PAP4B", "RSA Franklin": "RSAF",
                 "South Canterbury": "SCAN", "Vale of Kawerau": "VOK", "Wairarapa Fern and Thistle": "WAIR",
                 "Wellington Red Hackle": "WRH4B"},
    "Juvenile": {"Brisbane Boys College": "BBC_J", "Canterbury Caledonian Society": "CCS_J",
                 "City of Invercargill A": "INV_JA", "City of Invercargill B": "INV_JB",
                 "Lewis Turrell Memorial": "LT", "Manawatu Scottish": "MAN_J", "Papakura": "PAP_J",
                 "Scotch College (Melbourne)": "SCOTCH_J", "South Canterbury Celtic Combined": "SCC",
                 "St Andrew's College A": "STAC_JA", "St Andrew's College B": "STAC_JB", "Vale of Kawerau": "VOK_J",
                 "Wellington Red Hackle": "WRH_J"},
}

# Grade-3 bands that are the second band of a Grade 1 organisation
FEEDER_G3 = {"AD3", "CCS3"}
# Notes on identity assumptions (also listed in the write-up)
ASSUMPTIONS = [
    "The ILT City of Invercargill band placed in Grade 3 (2023-2025) and Grade 4A (2026) is treated as one band (INV2ND).",
    "The Celtic (Nelson) Grade 4B band of 2025-2026 is the 2027 Grade 4B entry. Celtic's former Grade 4A band (2023-2025) is separate.",
    "Manawatu Scottish's 2027 Grade 4A band is the band that won Grade 4B in 2026 (and placed 3rd in the combined Grade 4 at Square Day 2025).",
    "Metro Scottish's Grade 4A band (2023-2025) is the band that played Grade 3 in 2026.",
    "Scotch College, Brisbane Boys' College and BBC Old Collegians use their Australian No.1 band results.",
    "City of Auckland, Bay of Plenty, City of New Plymouth, Hawera, Papakura (4B) and Vale of Kawerau (Juvenile) have no results in the data and start from the grade average with wide uncertainty.",
]
