
"""
Töö: Logifailide analüüs Pythonis

Kirjeldus:
Programm loeb C:\\Temp kaustast kõik application.* logifailid.
Otsib vajalikud andmed (kasutajad, emailid jne),
loendab tulemused ja salvestab report.txt faili.

Käivitamine:
python log_analuus.py
"""

import os
import re
from datetime import datetime

folder = r"C:\\Temp"

data = {
    "filenames": [],
    "users": [],
    "databases": [],
    "archives": [],
    "systems": [],
    "messages": [],
    "emails": [],
    "dates": []
}

email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
date_pattern = r'\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\]'

files = []
for file in os.listdir(folder):
    if file.startswith('application.'):
        files.append(file)

files.sort()

# FAILIDE LUGEMINE
for file in files:
    data["filenames"].append(file)

    path = os.path.join(folder, file)

    with open(path, 'r', encoding='utf-8', errors='ignore') as f:
        for line in f:
            line = line.strip()

            # EMAILID
            data["emails"].extend(re.findall(email_pattern, line))

            # KUUPÄEVAD
            data["dates"].extend(re.findall(date_pattern, line))

            # LIHTSAD TUVASTUSED
            lower = line.lower()

            if 'user' in lower:
                data["users"].append(line)

            if 'database' in lower:
                data["databases"].append(line)

            if 'archive' in lower:
                data["archives"].append(line)

            if 'system' in lower or 'restart' in lower or 'update' in lower:
                data["systems"].append(line)

            if 'message' in lower or 'sent' in lower or 'received' in lower:
                data["messages"].append(line)


# DUPLIKAADID
def find_duplicates(lst):
    seen = {}
    duplicates = {}

    for item in lst:
        if item in seen:
            seen[item] += 1
            duplicates[item] = seen[item]
        else:
            seen[item] = 1

    return duplicates


duplicates = {
    key: find_duplicates(data[key])
    for key in data if key != "dates"
}

# KUUPÄEVADE TÖÖTLUS
parsed_dates = []

for d in data["dates"]:
    try:
        parsed_dates.append(datetime.strptime(d, "%Y-%m-%d %H:%M:%S"))
    except:
        pass

# CSV FAIL (DETAILNE INFO)
with open('report.csv', 'w', encoding='utf-8') as f:
    f.write("Category;Value\n")

    for key in data:
        for item in data[key]:
            f.write(f"{key};{item}\n")

    f.write("\n--- DUPLICATES ---\n")
    for key in duplicates:
        for item, count in duplicates[key].items():
            f.write(f"{key};{item};{count}\n")

# KONSOOLI KOONDTULEMUS (nõue)
print("---- KOKKUVÕTE ----")

print(f"Failid: {len(data['filenames'])}")
print(f"Kasutajad: {len(data['users'])}")
print(f"Andmebaasid: {len(data['databases'])}")
print(f"Arhiivid: {len(data['archives'])}")
print(f"Süsteemid: {len(data['systems'])}")
print(f"Sõnumid: {len(data['messages'])}")
print(f"E-mailid: {len(data['emails'])}")

# DUPLIKAADID KONSOOLIS (kokkuvõte)
print("\nDuplikaate leitud kategooriates:")

found = False
for key in duplicates:
    if duplicates[key]:
        print(f" - {key}: {len(duplicates[key])} erinevat duplikaati")
        found = True

if not found:
    print(" - Duplikaate ei leitud")

# KUUPÄEVAD KONSOOLI
if parsed_dates:
    print(f"\nVanim kuupäev: {min(parsed_dates)}")
    print(f"Uusim kuupäev: {max(parsed_dates)}")
else:
    print("\nKuupäevi ei leitud")