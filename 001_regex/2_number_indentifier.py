import re

text = 'In the year 2025, the Cavite State University reported an enrollment of 12,345 students across its campuses. The tuition per semester ranged from ₱15,000 to ₱25,000.4567, depending on the program. Meanwhile, the university’s library had over 50,000 books and approximately 3,450 journals. During the last IT Olympics held on 08/15/2024, around 1,200 participants joined, with winners receiving prizes worth $1,000 each. One student even set a record by solving 99 Python problems in just 2.5 hours. In another event, an e-sports match had a viewership of 10,500 online, lasting from 14:30 to 18:45. The cafeteria sold 250 meals daily at an average cost of ₱120.50. The new research lab, inaugurated on 2024-12-05, cost about ₱5,000,000, funded by a 3-year grant. A survey showed that 78% of students spend at least 4 hours per day studying, while 22% balance study with part-time jobs earning around ₱8,500 monthly.'

count = {
    'Date': [],
    'Time': [],
    'Students': [],
    'Money': [],
    'Library': [],
    'Percentage': [],

}

patterns = [
    r"\byear\s+\d+|\d{4}-\d{2}-\d{2}|\b\w*-year\w*\b|\b\d{2}/\d{2}/\d{4}\b",

    r"\d{2}:\d{2}|\d+(?:\.\d+)?\s+hours\b",

    r"\d+(?:\,\d+)\s+students\b",

    r"\$\d{1,3}(?:\,\d{3})*(?:\.\d+)?|\₱\d{1,3}(?:\,\d{3})*(?:\.\d{2})?",

    r"\d+\%"
]

regex = re.findall(patterns[4], text.lower())

print(regex)