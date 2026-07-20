import os
import csv
import random
import pandas as pd
from datetime import datetime, timedelta

# Define output path
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(DATA_DIR, exist_ok=True)

# List of 33 Districts of Telangana
DISTRICTS = [
    "Adilabad", "Bhadradri Kothagudem", "Hanamkonda", "Hyderabad", "Jagtial",
    "Jangaon", "Jayashankar Bhupalpally", "Jogulamba Gadwal", "Kamareddy", "Karimnagar",
    "Khammam", "Kumuram Bheem Asifabad", "Mahabubabad", "Mahabubnagar", "Mancherial",
    "Medak", "Medchal-Malkajgiri", "Mulugu", "Nagarkurnool", "Nalgonda",
    "Narayanpet", "Nirmal", "Nizamabad", "Peddapalli", "Rajanna Sircilla",
    "Rangareddy", "Sangareddy", "Siddipet", "Suryapet", "Vikarabad",
    "Wanaparthy", "Warangal", "Yadadri Bhuvanagiri"
]

# Areas for each of the 33 districts (makes 102 stations in total)
# Hyderabad, Warangal, and Karimnagar get 4 stations, other 30 districts get 3 stations.
# 30 * 3 + 3 * 4 = 102 stations.
DISTRICT_AREAS = {
    "Adilabad": ["Adilabad Town", "Utnoor", "Bela"],
    "Bhadradri Kothagudem": ["Kothagudem", "Bhadrachalam", "Yellandu"],
    "Hanamkonda": ["Hanamkonda", "Kazipet", "Gopalapuram"],
    "Hyderabad": ["Banjara Hills", "Punjagutta", "Charminar", "Jubilee Hills"],
    "Jagtial": ["Jagtial Town", "Korutla", "Metpally"],
    "Jangaon": ["Jangaon Town", "Station Ghanpur", "Palakurthy"],
    "Jayashankar Bhupalpally": ["Bhupalpally", "Kataram", "Mahadevpur"],
    "Jogulamba Gadwal": ["Gadwal Town", "Alampur", "Dharur"],
    "Kamareddy": ["Kamareddy Town", "Banswada", "Yellareddy"],
    "Karimnagar": ["Karimnagar I Town", "Karimnagar II Town", "Karimnagar III Town", "Choppadandi"],
    "Khammam": ["Khammam Town", "Wyra", "Sathupally"],
    "Kumuram Bheem Asifabad": ["Asifabad", "Kagaznagar", "Sirpur"],
    "Mahabubabad": ["Mahabubabad Town", "Dornakal", "Kuravi"],
    "Mahabubnagar": ["Mahabubnagar Town", "Jadcherla", "Devarkadra"],
    "Mancherial": ["Mancherial Town", "Bellampally", "Chennur"],
    "Medak": ["Medak Town", "Narsapur", "Ramayampet"],
    "Medchal-Malkajgiri": ["Balanagar", "Malkajgiri", "Alwal"],
    "Mulugu": ["Mulugu Town", "Eturnagaram", "Venkatapuram"],
    "Nagarkurnool": ["Nagarkurnool Town", "Kalwakurthy", "Kollapur"],
    "Nalgonda": ["Nalgonda Town", "Miryalaguda", "Devarakonda"],
    "Narayanpet": ["Narayanpet Town", "Kosgi", "Makthal"],
    "Nirmal": ["Nirmal Town", "Bhainsa", "Khanapur"],
    "Nizamabad": ["Nizamabad Town", "Armoor", "Bodhan"],
    "Peddapalli": ["Peddapalli Town", "Ramagundam", "Manthani"],
    "Rajanna Sircilla": ["Sircilla Town", "Vemulawada", "Mustabad"],
    "Rangareddy": ["Rajendranagar", "Gachibowli", "Sherilingampally"],
    "Sangareddy": ["Sangareddy Town", "Patancheru", "Zaheerabad"],
    "Siddipet": ["Siddipet Town", "Gajwel", "Husnabad"],
    "Suryapet": ["Suryapet Town", "Kodad", "Huzurnagar"],
    "Vikarabad": ["Vikarabad Town", "Tandur", "Pargi"],
    "Wanaparthy": ["Wanaparthy Town", "Pebbair", "Kothakota"],
    "Warangal": ["Intezargunj", "Mills Colony", "Mamnoor", "Subedari"],
    "Yadadri Bhuvanagiri": ["Bhongir", "Alair", "Choutuppal"]
}

# Name pool for realistic Indian/Telangana names
FIRST_NAMES = [
    "Srinivas", "Ramesh", "Venkatesh", "Rama", "Krishna", "Satish", "Rajesh", "Anitha", 
    "Lakshmi", "Sandhya", "Bharathi", "Kiran", "Vikram", "Praveen", "Arjun", "Sandeep", 
    "Kalyan", "Bhaskar", "Sekhar", "Jagan", "Narendra", "Chandra", "Madhavi", "Radhika", 
    "Gopal", "Laxman", "Raghav", "Jafar", "Konda", "Mahesh", "Naveen", "Prasad", "Ravi", 
    "Shankar", "Sudhakar", "Suresh", "Vijay", "Vinay", "Harish", "Mohan", "Pradeep",
    "Sai", "Sunil", "Anil", "Kartik", "Kondal", "Vamshi", "Sharada", "Swapna", "Preethi"
]

LAST_NAMES = [
    "Rao", "Reddy", "Mudiraj", "Gupta", "Khan", "Yadav", "Bhat", "Joshi", "Saini", 
    "Kumar", "Choudhary", "Naidu", "Sharma", "Goud", "Chary", "Kuruma", "Karan", 
    "Dutt", "Babu", "Raju", "Verma", "Singh", "Patel", "Reddem", "Kalyani", "Nair",
    "Somisetty", "Kiran", "Babu", "Laxmi", "Pillai", "Prabhakar", "Venkat"
]

def get_random_name():
    return f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"

def get_random_phone():
    return str(random.randint(7000000000, 9999999999))

def get_random_aadhaar():
    return f"XXXX XXXX {random.randint(1000, 9999)}"

# Generate base pools
# 1. Police Stations (Exactly 102)
stations_pool = []
station_idx = 1
for district, areas in DISTRICT_AREAS.items():
    for area in areas:
        station_name = f"{area} PS"
        # Determine Zone based on district and area
        if district in ["Hyderabad", "Rangareddy", "Medchal-Malkajgiri"]:
            zone = f"Cyberabad Zone-{random.randint(1, 3)}"
        elif district in ["Warangal", "Hanamkonda"]:
            zone = f"Warangal Commissionerate Zone-{random.randint(1, 2)}"
        else:
            zone = f"{district} Zone"
        
        stations_pool.append({
            "station_id": f"PS{station_idx:03d}",
            "police_station": station_name,
            "district": district,
            "zone": zone,
            "phone": f"040200{station_idx:03d}" if district == "Hyderabad" else f"087020{station_idx:03d}"
        })
        station_idx += 1

# Write police_stations.csv
with open(os.path.join(DATA_DIR, "police_stations.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["station_id", "police_station", "district", "zone", "phone"])
    writer.writeheader()
    writer.writerows(stations_pool)
print(f"Generated police_stations.csv: {len(stations_pool)} rows")

# 2. Crime Categories (Exactly 18)
crime_categories = [
    {"crime_id": "CC001", "crime_type": "Theft", "law_section": "BNS Section 303 - Theft", "priority": "Medium", "department": "Local Police"},
    {"crime_id": "CC002", "crime_type": "Vehicle Theft", "law_section": "BNS Section 303 - Theft", "priority": "Medium", "department": "Local Police"},
    {"crime_id": "CC003", "crime_type": "Cyber Crime", "law_section": "IT Act Section 66D - Computer Cheating", "priority": "High", "department": "Cyber Crime Cell"},
    {"crime_id": "CC004", "crime_type": "Fraud", "law_section": "BNS Section 318 - Cheating", "priority": "High", "department": "Economic Offences Wing"},
    {"crime_id": "CC005", "crime_type": "Assault", "law_section": "BNS Section 115 - Hurt", "priority": "Medium", "department": "Local Police"},
    {"crime_id": "CC006", "crime_type": "Murder", "law_section": "BNS Section 103 - Murder", "priority": "Critical", "department": "Law & Order"},
    {"crime_id": "CC007", "crime_type": "Robbery", "law_section": "BNS Section 309 - Robbery", "priority": "High", "department": "Law & Order"},
    {"crime_id": "CC008", "crime_type": "Burglary", "law_section": "BNS Section 331 - House-trespass", "priority": "High", "department": "Local Police"},
    {"crime_id": "CC009", "crime_type": "Kidnapping", "law_section": "BNS Section 137 - Kidnapping", "priority": "Critical", "department": "Law & Order"},
    {"crime_id": "CC010", "crime_type": "Extortion", "law_section": "BNS Section 308 - Extortion", "priority": "High", "department": "Local Police"},
    {"crime_id": "CC011", "crime_type": "Narcotics", "law_section": "NDPS Act Section 20 - Drug Possession", "priority": "High", "department": "Anti-Narcotics Cell"},
    {"crime_id": "CC012", "crime_type": "Domestic Violence", "law_section": "BNS Section 85 - Domestic Violence", "priority": "High", "department": "Women Protection Cell"},
    {"crime_id": "CC013", "crime_type": "Sexual Harassment", "law_section": "BNS Section 74 - Outraging Modesty", "priority": "High", "department": "Women Protection Cell"},
    {"crime_id": "CC014", "crime_type": "Riot", "law_section": "BNS Section 189 - Rioting", "priority": "Medium", "department": "Law & Order"},
    {"crime_id": "CC015", "crime_type": "Land Grabbing", "law_section": "Telangana Land Grabbing Prohibition Act", "priority": "High", "department": "Land Grabbing Cell"},
    {"crime_id": "CC016", "crime_type": "Gambling", "law_section": "Telangana Gaming Act - Illegal Gambling", "priority": "Low", "department": "Local Police"},
    {"crime_id": "CC017", "crime_type": "Public Nuisance", "law_section": "BNS Section 292 - Public Nuisance", "priority": "Low", "department": "Local Police"},
    {"crime_id": "CC018", "crime_type": "Arson", "law_section": "BNS Section 326 - Mischief by Fire", "priority": "High", "department": "Law & Order"}
]

with open(os.path.join(DATA_DIR, "crime_categories.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["crime_id", "crime_type", "law_section", "priority", "department"])
    writer.writeheader()
    writer.writerows(crime_categories)
print(f"Generated crime_categories.csv: {len(crime_categories)} rows")

# 3. Users / Officers (Exactly 120)
# U001: Admin
# U002 - U031: Station Head (30 of them)
# U032 - U120: Officer (89 of them)
# Total: 120 users
users_pool = []

# Admin User
users_pool.append({
    "User ID": "U001",
    "Name": "System Admin",
    "Badge ID": "ADMIN001",
    "Email": "admin@tsp.gov.in",
    "Password (Hashed)": "hashed_password",
    "Role": "Admin",
    "Police Station": "",
    "District": "",
    "Phone": get_random_phone(),
    "Status": "Active"
})

# Station Heads (30 of them)
assigned_sh_stations = random.sample(stations_pool, 30)
for idx in range(30):
    st = assigned_sh_stations[idx]
    users_pool.append({
        "User ID": f"U{idx+2:03d}",
        "Name": get_random_name(),
        "Badge ID": f"TG{idx+1002:04d}",
        "Email": f"officer{idx+2}@tsp.gov.in",
        "Password (Hashed)": "hashed_password",
        "Role": "Station Head",
        "Police Station": st["police_station"],
        "District": st["district"],
        "Phone": get_random_phone(),
        "Status": "Active"
    })

# Officers (89 of them)
for idx in range(89):
    st = random.choice(stations_pool)
    users_pool.append({
        "User ID": f"U{idx+32:03d}",
        "Name": get_random_name(),
        "Badge ID": f"TG{idx+1032:04d}",
        "Email": f"officer{idx+32}@tsp.gov.in",
        "Password (Hashed)": "hashed_password",
        "Role": "Officer",
        "Police Station": st["police_station"],
        "District": st["district"],
        "Phone": get_random_phone(),
        "Status": "Active"
    })

# Write users.csv to root and users.xlsx to data
users_df = pd.DataFrame(users_pool)
users_df.to_csv(os.path.join(os.path.dirname(__file__), "..", "users.csv"), index=False, encoding="utf-8")
users_df.to_excel(os.path.join(DATA_DIR, "users.xlsx"), index=False)
print(f"Generated users.csv (root) & users.xlsx (data): {len(users_pool)} rows")

# 4. Generate Date Range from 2025-01-01 to 2026-07-17 (Exactly 563 days)
START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2026, 7, 17)
DATES_POOL = [START_DATE + timedelta(days=x) for x in range((END_DATE - START_DATE).days + 1)]
print(f"Validating Dates Pool length: {len(DATES_POOL)} (Expected: 563)")

# Pre-generate templates for realistic descriptions of incidents based on Crime Categories
COMPLAINT_TEMPLATES = {
    "Theft": [
        "A gold chain of about {val} tolas was snatched from my wife's neck by two unidentified bike-borne persons near {loc}.",
        "My wallet containing credit cards and cash was stolen while I was boarding a bus near {loc}.",
        "Someone stole our water pump and electrical copper wires from the construction site at {loc}."
    ],
    "Vehicle Theft": [
        "I parked my Honda Activa scooter (number {plate}) near the shopping complex in {loc}. When I returned, it was missing.",
        "My Hero Splendor motorcycle (registration {plate}) was stolen from outside my house in {loc} during the night.",
        "My Maruti Swift car (number {plate}) was stolen from the public parking lot near {loc}."
    ],
    "Cyber Crime": [
        "Someone created a fake profile of mine on Instagram using my photos and is demanding money from my friends near {loc}.",
        "I received a message offering a work-from-home job and ended up losing {val} rupees in a Telegram rating scam.",
        "My credit card was charged {val} rupees without any OTP verification or request near {loc}."
    ],
    "Fraud": [
        "A local builder collected {val} rupees as advance for an apartment in {loc} and has since locked his office and disappeared.",
        "An agent promised to secure a government job in Telangana and took {val} rupees cash, but now he is not lifting calls.",
        "A shopkeeper in {loc} sold fake duplicate seeds of cotton to farmers under a popular brand name."
    ],
    "Assault": [
        "Neighbor quarreled with us regarding a trash disposal issue in {loc} and attacked my father, causing hand fracture.",
        "A group of people stopped my auto near {loc} and beat me up over a minor road rage argument.",
        "During a local temple function in {loc}, some drunk youngsters assaulted security staff."
    ],
    "Murder": [
        "An unidentified dead body of a man aged around 35 was found with throat slit near the canal in {loc}.",
        "A family dispute turned violent in {loc}, resulting in the death of a woman due to head injuries inflicted by her husband.",
        "A youth was stabbed to death by rivals near the municipal playground in {loc}."
    ],
    "Robbery": [
        "At gunpoint, three masked men broke into a grocery shop near {loc} and snatched {val} rupees cash from the cash counter.",
        "Two muggers blocked my way on the flyover near {loc} and took my phone and watch at knife-point.",
        "A delivery boy was stopped in a lonely lane near {loc} and robbed of his cash bag and bike keys."
    ],
    "Burglary": [
        "We went to our native place for the weekend. When we returned to our home in {loc}, the lock was broken and gold was stolen.",
        "A pharmacy near {loc} was burglarized at night; thieves broke the shutter and stole {val} rupees from the safe.",
        "Locked flat in an apartment complex at {loc} was broken open and household silver items were looted."
    ],
    "Kidnapping": [
        "A 6-year-old child went to buy chocolates from a shop near {loc} and was bundled into a black car by unknown people.",
        "A college student went missing from near {loc}; parents received a ransom call demanding {val} rupees.",
        "A businessman was forcibly abducted from his office gate near {loc} by armed goons."
    ],
    "Extortion": [
        "Local gang members visited my newly opened restaurant in {loc} and demanded {val} rupees monthly protection money.",
        "A construction company supervisor was threatened with dire consequences if they don't pay Mamool near {loc}.",
        "Received WhatsApp threatening calls from a foreign number asking for money to stop posting defamatory videos."
    ],
    "Narcotics": [
        "Found two youths selling suspicious weed packets in a small paper roll near a college campus in {loc}.",
        "Based on credible info, a drug peddler carrying Ganja was intercepted near {loc} bus stand.",
        "A raid at a private farmhouse near {loc} led to the recovery of illegal synthetic drugs."
    ],
    "Domestic Violence": [
        "My husband and in-laws are constantly harassing me for additional dowry and threw me out of the house in {loc}.",
        "A woman was severely beaten up by her husband under the influence of alcohol at their residence in {loc}.",
        "Harassment and domestic torture by family members of the husband reported from {loc}."
    ],
    "Sexual Harassment": [
        "A group of boys regularly stand near the women's college bus stop in {loc} and pass vulgar remarks at girls.",
        "An auto driver misbehaved and made inappropriate gestures towards a female passenger near {loc}.",
        "Harassment of a female corporate employee by a supervisor reported near {loc} office park."
    ],
    "Riot": [
        "Two political factions clashed during a rally near {loc}, stone-pelting and damage to public buses reported.",
        "An aggressive mob assembled near the municipal office in {loc}, burning tires and damaging local shops.",
        "Clash between two groups regarding land boundary near {loc} turned violent with steel rods and sticks."
    ],
    "Land Grabbing": [
        "An ancestral plot of 200 sq yards in {loc} has been occupied by local land grabbers using forged documents.",
        "Some local strongmen built a compound wall overnight on a government school land in {loc}.",
        "A retired officer's vacant plot near {loc} was illegally encroached and temporary sheds were erected."
    ],
    "Gambling": [
        "An illegal card gambling game (Matka) was being operated inside an abandoned shed near {loc}.",
        "A raid conducted at a club house in {loc} led to the arrest of 12 people playing cards for high stakes.",
        "Online betting syndicate operating from a rented apartment in {loc} was busted."
    ],
    "Public Nuisance": [
        "A local function hall near {loc} is playing DJ music at extremely high volume beyond midnight, causing distress.",
        "A group of youngsters perform dangerous bike racing and wheelies on the main road near {loc} every night.",
        "Drunk people gather near the wine shop in {loc} and block the sidewalk, creating trouble for ladies."
    ],
    "Arson": [
        "An empty school bus parked on the street near {loc} was set on fire by miscreants.",
        "A cotton warehouse in {loc} was set ablaze due to personal enmity, causing massive property loss.",
        "A temporary market stall near {loc} was intentionally burnt down at night."
    ]
}

# 5. Complaints (Exactly 1000)
complaints_pool = []
used_complaint_ids = set()

for c_idx in range(1, 1001):
    comp_id = f"C{c_idx:04d}"
    citizen = get_random_name()
    phone = get_random_phone()
    aadhaar = get_random_aadhaar()
    
    # Choose a random category
    cat = random.choice(crime_categories)
    crime_type = cat["crime_type"]
    priority = cat["priority"]
    dept = cat["department"]
    
    # Choose a random date
    c_date = random.choice(DATES_POOL).strftime("%Y-%m-%d")
    
    # Status
    status = random.choice(["Open", "Closed", "In Progress", "Pending"])
    
    # Generate realistic details using template
    station = random.choice(stations_pool)
    loc = f"{station['police_station']} area in {station['district']}"
    val = f"{random.choice([2, 3, 5, 8])}" if "chain" in str(COMPLAINT_TEMPLATES[crime_type]) else f"{random.randint(10000, 500000)}"
    plate = f"TS0{random.randint(7,9)}{random.choice(['EX','YA','TD','KE','ZZ'])}{random.randint(1000,9999)}"
    
    template = random.choice(COMPLAINT_TEMPLATES[crime_type])
    complaint_desc = template.format(loc=loc, val=val, plate=plate)
    
    # Pick a random officer to assign (U032 to U120 are general officers)
    assigned_off = random.choice(users_pool[31:])  # slice U032 onwards (index 31 is U032)
    off_id = int(assigned_off["User ID"][1:])
    
    complaints_pool.append({
        "Complaint ID": comp_id,
        "Citizen Name": citizen,
        "Phone": phone,
        "Aadhaar": aadhaar,
        "Complaint": complaint_desc,
        "AI Classification": crime_type,
        "Priority": priority,
        "Department": dept,
        "Date": c_date,
        "Status": status,
        "assigned_officer_id": off_id
    })

# Write complaints.csv
with open(os.path.join(DATA_DIR, "complaints.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "Complaint ID", "Citizen Name", "Phone", "Aadhaar", "Complaint", 
        "AI Classification", "Priority", "Department", "Date", "Status", "assigned_officer_id"
    ])
    writer.writeheader()
    writer.writerows(complaints_pool)
print(f"Generated complaints.csv: {len(complaints_pool)} rows")

# 6. FIR Records (Exactly 1000)
# Match 1-to-1 with Complaints for maximum integrity and logic
fir_records = []
for idx, comp in enumerate(complaints_pool):
    fir_id = f"FIR{idx+1:04d}"
    
    # Incident Date is usually the complaint date or 1-2 days before
    comp_dt = datetime.strptime(comp["Date"], "%Y-%m-%d")
    inc_dt = (comp_dt - timedelta(days=random.randint(0, 2))).strftime("%Y-%m-%d")
    
    # Choose a matching section
    cat = [c for c in crime_categories if c["crime_type"] == comp["AI Classification"]][0]
    section = cat["law_section"]
    
    # Associated station & officer
    matching_stations = [s for s in stations_pool if s["police_station"] in comp["Complaint"]]
    if matching_stations:
        station = matching_stations[0]
    else:
        station = random.choice(stations_pool)
        
    district = station["district"]
    ps_name = station["police_station"]
    
    # Associated officer from that station if possible, else random
    station_officers = [u for u in users_pool if u["Police Station"] == ps_name and u["Role"] == "Officer"]
    if station_officers:
        off = random.choice(station_officers)
    else:
        off = random.choice(users_pool[31:])
        
    off_label = f"Officer{int(off['User ID'][1:])}" # matches "Officer74" style in original
    
    # Map complaint status to FIR status: "Open", "Under Investigation", "Chargesheeted", "Closed"
    status_map = {
        "Open": "Open",
        "In Progress": "Under Investigation",
        "Pending": "Open",
        "Closed": "Closed"
    }
    fir_status = status_map[comp["Status"]]
    if fir_status == "Closed" and random.random() > 0.5:
        fir_status = "Chargesheet"
    
    fir_records.append({
        "FIR ID": fir_id,
        "Complaint ID": comp["Complaint ID"],
        "Victim Name": comp["Citizen Name"],
        "Crime Type": comp["AI Classification"],
        "IPC/BNS Section": section,
        "Incident Date": inc_dt,
        "Location": district,
        "Police Station": ps_name,
        "Officer": off_label,
        "Status": fir_status
    })

# Write fir_records.csv
with open(os.path.join(DATA_DIR, "fir_records.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "FIR ID", "Complaint ID", "Victim Name", "Crime Type", "IPC/BNS Section", 
        "Incident Date", "Location", "Police Station", "Officer", "Status"
    ])
    writer.writeheader()
    writer.writerows(fir_records)
print(f"Generated fir_records.csv: {len(fir_records)} rows")

# 7. Case Assignments (Exactly 500)
# Assigned to first 500 FIR records
case_assignments = []
for idx in range(500):
    fir = fir_records[idx]
    case_id = f"CASE{idx+1:04d}"
    
    # Find matching officer details
    off_num = int(fir["Officer"].replace("Officer", ""))
    off = [u for u in users_pool if u["User ID"] == f"U{off_num:03d}"][0]
    
    assigned_dt = (datetime.strptime(fir["Incident Date"], "%Y-%m-%d") + timedelta(days=random.randint(1, 3))).strftime("%Y-%m-%d")
    
    status = "In Progress"
    if fir["Status"] == "Closed":
        status = "Completed"
    elif fir["Status"] == "Open":
        status = "Assigned"
        
    case_assignments.append({
        "case_id": case_id,
        "fir_id": fir["FIR ID"],
        "officer_name": off["Name"],
        "badge_id": off["Badge ID"],
        "assigned_date": assigned_dt,
        "status": status
    })

# Write case_assignments.csv
with open(os.path.join(DATA_DIR, "case_assignments.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["case_id", "fir_id", "officer_name", "badge_id", "assigned_date", "status"])
    writer.writeheader()
    writer.writerows(case_assignments)
print(f"Generated case_assignments.csv: {len(case_assignments)} rows")

# 8. Criminal Records (Exactly 500)
criminal_records = []
cr_aliases = ["Wicket Rahman", "Bullet Chandra", "Silent Shiva", "Blade Prasad", "Cable Raju", "Katta Srinu", "Double Goud"]

for idx in range(1, 501):
    crim_id = f"CR{idx:04d}"
    
    name_base = get_random_name()
    if random.random() > 0.5:
        name = f"{name_base} alias '{random.choice(cr_aliases)}'"
    else:
        name = name_base
        
    age = random.randint(19, 65)
    gender = "Male" if random.random() > 0.1 else "Female"
    aadhaar = get_random_aadhaar()
    phone = get_random_phone()
    
    district = random.choice(DISTRICTS)
    address = f"H.No {random.randint(1,100)}-{random.randint(1,100)}, Main Market road, {district}"
    
    prev_firs = random.randint(1, 12)
    arrest_history = "Yes" if prev_firs > 2 else "No"
    
    status = random.choice(["Absconding", "In Custody", "Active", "Rehabilitated"])
    
    criminal_records.append({
        "criminal_id": crim_id,
        "name": name,
        "age": age,
        "gender": gender,
        "aadhaar": aadhaar,
        "phone": phone,
        "address": address,
        "district": district,
        "previous_firs": prev_firs,
        "arrest_history": arrest_history,
        "status": status
    })

# Write criminal_records.csv
with open(os.path.join(DATA_DIR, "criminal_records.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "criminal_id", "name", "age", "gender", "aadhaar", "phone", 
        "address", "district", "previous_firs", "arrest_history", "status"
    ])
    writer.writeheader()
    writer.writerows(criminal_records)
print(f"Generated criminal_records.csv: {len(criminal_records)} rows")

# 9. Missing Persons (Exactly 300)
missing_persons = []
for idx in range(1, 301):
    mp_id = f"MP{idx:04d}"
    name = get_random_name()
    age = random.randint(4, 75)
    gender = random.choice(["Male", "Female"])
    
    station = random.choice(stations_pool)
    district = station["district"]
    ps_name = station["police_station"]
    
    last_seen_desc = f"Near {random.choice(['Hanuman Temple', 'Railway Station', 'Bus Stand', 'Government High School', 'Metro Pillar ' + str(random.randint(10,200))])} in {ps_name.replace(' PS', '')}"
    m_date = random.choice(DATES_POOL).strftime("%Y-%m-%d")
    status = random.choice(["Missing", "Found"])
    
    missing_persons.append({
        "missing_id": mp_id,
        "name": name,
        "age": age,
        "gender": gender,
        "last_seen": last_seen_desc,
        "district": district,
        "police_station": ps_name,
        "missing_date": m_date,
        "status": status
    })

# Write missing_persons.csv
with open(os.path.join(DATA_DIR, "missing_persons.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "missing_id", "name", "age", "gender", "last_seen", 
        "district", "police_station", "missing_date", "status"
    ])
    writer.writeheader()
    writer.writerows(missing_persons)
print(f"Generated missing_persons.csv: {len(missing_persons)} rows")

# 10. Vehicle Records (Exactly 500)
vehicle_records = []
for idx in range(500):
    district = random.choice(DISTRICTS)
    dist_code = random.randint(7, 36)
    letters = "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=2))
    num = random.randint(1000, 9999)
    plate = f"TS{dist_code:02d}{letters}{num}"
    
    owner = get_random_name()
    v_type = random.choice(["Car", "Bike", "Scooter", "Auto", "Truck"])
    
    reg_date = (datetime(2020, 1, 1) + timedelta(days=random.randint(0, 2000))).strftime("%Y-%m-%d")
    prev_comp = random.randint(0, 4)
    status = random.choice(["Active", "Stolen", "Suspicious", "Scrapped"])
    
    vehicle_records.append({
        "vehicle_number": plate,
        "owner_name": owner,
        "vehicle_type": v_type,
        "registration_date": reg_date,
        "district": district,
        "previous_complaints": prev_comp,
        "status": status
    })

# Write vehicle_records.csv
with open(os.path.join(DATA_DIR, "vehicle_records.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=[
        "vehicle_number", "owner_name", "vehicle_type", "registration_date", 
        "district", "previous_complaints", "status"
    ])
    writer.writeheader()
    writer.writerows(vehicle_records)
print(f"Generated vehicle_records.csv: {len(vehicle_records)} rows")

# 11. Evidence (Exactly 500)
evidence_pool = []
for idx in range(1, 501):
    ev_id = f"E{idx:04d}"
    fir = fir_records[idx-1]
    
    ev_type = random.choice(["CCTV Footage", "Weapon of Offence", "Mobile Phone CDR Copy", "Recovered Gold Ornament", "Fingerprint Report", "Forged Document"])
    
    fir_dt = datetime.strptime(fir["Incident Date"], "%Y-%m-%d")
    upload_dt = (fir_dt + timedelta(days=random.randint(1, 10))).strftime("%Y-%m-%d")
    
    desc = f"Recovered evidence related to {fir['Crime Type']} case at {fir['Location']}. Details: {ev_type} analyzed by forensics."
    
    evidence_pool.append({
        "evidence_id": ev_id,
        "fir_id": fir["FIR ID"],
        "evidence_type": ev_type,
        "description": desc,
        "uploaded_by": fir["Officer"],
        "upload_date": upload_dt
    })

# Write evidence.csv
with open(os.path.join(DATA_DIR, "evidence.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["evidence_id", "fir_id", "evidence_type", "description", "uploaded_by", "upload_date"])
    writer.writeheader()
    writer.writerows(evidence_pool)
print(f"Generated evidence.csv: {len(evidence_pool)} rows")

# 12. Reports (Exactly 200)
reports_pool = []
for idx in range(1, 201):
    rep_id = f"R{idx:04d}"
    rep_type = random.choice(["Weekly", "Monthly", "Annual"])
    
    off = random.choice(users_pool[1:])
    off_label = f"Officer{int(off['User ID'][1:])}"
    
    rep_date = random.choice(DATES_POOL).strftime("%Y-%m-%d")
    cases = random.randint(5, 80)
    summary = f"Routine law & order report compiled for police administration in the district of {off['District'] or 'Hyderabad'}. Covered {cases} active situations."
    
    reports_pool.append({
        "report_id": rep_id,
        "report_type": rep_type,
        "generated_by": off_label,
        "report_date": rep_date,
        "cases_covered": cases,
        "summary": summary
    })

# Write reports.csv
with open(os.path.join(DATA_DIR, "reports.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["report_id", "report_type", "generated_by", "report_date", "cases_covered", "summary"])
    writer.writeheader()
    writer.writerows(reports_pool)
print(f"Generated reports.csv: {len(reports_pool)} rows")

# 13. Chat History (Exactly 1000)
chat_pool = []
questions_pool = [
    "How to investigate cyber fraud under IT Act 66D?",
    "What is the procedure for BNS Section 303 for theft?",
    "What are the guidelines for registering an FIR for domestic violence?",
    "Show me procedures under BNS Section 115 for assault.",
    "Explain BNS Section 103 procedure.",
    "What steps to follow for vehicle theft investigations in Telangana?",
    "What is the process for reporting missing person files?",
    "How to handle seizure of narcotics under NDPS Act?",
    "Check law details on land grabbing in Hyderabad."
]

for idx in range(1, 1001):
    chat_id = f"CHAT{idx:04d}"
    off = random.choice(users_pool[1:])
    off_label = f"Officer{int(off['User ID'][1:])}"
    
    question = random.choice(questions_pool)
    ai_resp = f"AI Response answering query: {question} with relevant sections and legal guidelines for police officers in Telangana."
    
    c_time = random.choice(DATES_POOL)
    c_time = c_time.replace(hour=random.randint(0, 23), minute=random.randint(0, 59), second=random.randint(0, 59))
    time_str = c_time.strftime("%Y-%m-%dT%H:%M:%S")
    
    tokens = random.randint(200, 1200)
    
    chat_pool.append({
        "chat_id": chat_id,
        "officer": off_label,
        "question": question,
        "ai_response": ai_resp,
        "date_time": time_str,
        "tokens_used": tokens
    })

# Write chat_history.csv
with open(os.path.join(DATA_DIR, "chat_history.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["chat_id", "officer", "question", "ai_response", "date_time", "tokens_used"])
    writer.writeheader()
    writer.writerows(chat_pool)
print(f"Generated chat_history.csv: {len(chat_pool)} rows")

# 14. Dashboard Stats (Exactly 563)
dashboard_pool = []

total_firs = 1000
solved_cases = 680
pending_cases = 850
missing_persons = 45
criminal_records = 800
cyber_cases = 85

for d in DATES_POOL:
    total_firs += random.choice([0, 1, 2, 3])
    solved_cases += random.choice([0, 1, 2])
    pending_cases = total_firs - solved_cases + random.randint(-5, 5)
    if pending_cases < 0:
        pending_cases = 0
    missing_persons += random.choice([-2, -1, 0, 1, 2])
    if missing_persons < 10:
        missing_persons = 10
    criminal_records += random.choice([0, 0, 1])
    cyber_cases += random.choice([0, 0, 1])
    
    dashboard_pool.append({
        "date": d.strftime("%Y-%m-%d"),
        "total_firs": total_firs,
        "solved_cases": solved_cases,
        "pending_cases": pending_cases,
        "missing_persons": missing_persons,
        "criminal_records": criminal_records,
        "cyber_cases": cyber_cases
    })

# Write dashboard_stats.csv
with open(os.path.join(DATA_DIR, "dashboard_stats.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "total_firs", "solved_cases", "pending_cases", "missing_persons", "criminal_records", "cyber_cases"])
    writer.writeheader()
    writer.writerows(dashboard_pool)
print(f"Generated dashboard_stats.csv: {len(dashboard_pool)} rows")

print("\nAll files successfully generated inside data/ folder!")
