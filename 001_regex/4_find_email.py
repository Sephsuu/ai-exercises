import re
import pprint

emails = [
    "joseph123@gmail.com",
    "mary.jane@yahoo.com",
    "alexander99@outlook.com",
    "sophie_smith@hotmail.com",
    "mike_brown@protonmail.com",
    "emma.wilson@gmail.com",
    "john-doe@company.org",
    "lucas.evans@students.cvsu.edu",
    "charlotte@icloud.com",
    "david.lee@yahoo.com",
    "hannah_miller@company.com",
    "mark_zucker@facebook.com",
    "linda_rose@outlook.com",
    "stephen.king@writer.net",
    "maria.joseph@school.edu",
    "peter_parker@marvel.com",
    "clark.kent@dailyplanet.org",
    "bruce.wayne@wayneenterprises.com",
    "tony.stark@starkindustries.io",
    "natasha_romanoff@shield.gov"
]

patterns = [
    r"\w*@gmail.com\b",

    r"([^@]+)@",

    r"\w*.edu\b",

    r"@([^@]+)",

    r"\d"
]

match = [i for i in emails if re.findall(patterns[4], i)]

pprint.pprint(match)