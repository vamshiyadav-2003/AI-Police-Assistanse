import os
from pathlib import Path
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

BACKEND_DIR = Path(__file__).resolve().parent
load_dotenv(BACKEND_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    print("ERROR: DATABASE_URL not found.")
    exit(1)

def run_verification():
    engine = create_engine(DATABASE_URL)
    
    queries = {
        "police_stations (raw)": "SELECT COUNT(*) FROM raw_police_stations",
        "users (raw)": "SELECT COUNT(*) FROM raw_users",
        "crime_categories (raw)": "SELECT COUNT(*) FROM raw_crime_categories",
        "complaints (raw)": "SELECT COUNT(*) FROM raw_complaints",
        "fir_records (raw)": "SELECT COUNT(*) FROM raw_fir_records",
        "case_assignments (raw)": "SELECT COUNT(*) FROM raw_case_assignments",
        "criminal_records (raw)": "SELECT COUNT(*) FROM raw_criminal_records",
        "missing_persons (raw)": "SELECT COUNT(*) FROM raw_missing_persons",
        "vehicle_records (raw)": "SELECT COUNT(*) FROM raw_vehicle_records",
        "evidence (raw)": "SELECT COUNT(*) FROM raw_evidence",
        "reports (raw)": "SELECT COUNT(*) FROM raw_reports",
        "chat_history (raw)": "SELECT COUNT(*) FROM raw_chat_history",
        "dashboard_stats (raw)": "SELECT COUNT(*) FROM raw_dashboard_stats",
        
        "officers (app)": "SELECT COUNT(*) FROM officers",
        "cases (app)": "SELECT COUNT(*) FROM cases",
        "missing_persons (app)": "SELECT COUNT(*) FROM missing_persons",
    }
    
    print("=== DATABASE RECORD COUNTS VERIFICATION ===")
    
    all_matched = True
    expected_counts = {
        "police_stations (raw)": 102,
        "users (raw)": 120,
        "crime_categories (raw)": 18,
        "complaints (raw)": 1000,
        "fir_records (raw)": 1000,
        "case_assignments (raw)": 500,
        "criminal_records (raw)": 500,
        "missing_persons (raw)": 300,
        "vehicle_records (raw)": 500,
        "evidence (raw)": 500,
        "reports (raw)": 200,
        "chat_history (raw)": 1000,
        "dashboard_stats (raw)": 563,
        
        "officers (app)": 120,
        "cases (app)": 1000,
        "missing_persons (app)": 300,
    }
    
    with engine.connect() as conn:
        for name, query in queries.items():
            try:
                count = conn.execute(text(query)).scalar()
                expected = expected_counts[name]
                status = "OK" if count == expected else "MISMATCH"
                if count != expected:
                    all_matched = False
                print(f"  {name:<25}: Count = {count:<5} (Expected = {expected}) -> {status}")
            except Exception as e:
                print(f"  {name:<25}: ERROR executing query: {e}")
                all_matched = False
                
    # Verify districts
    try:
        with engine.connect() as conn:
            # count unique districts in raw_police_stations
            dist_count = conn.execute(text("SELECT COUNT(DISTINCT district) FROM raw_police_stations")).scalar()
            expected_dist = 33
            status_dist = "OK" if dist_count == expected_dist else "MISMATCH"
            if dist_count != expected_dist:
                all_matched = False
            print(f"  districts (raw_ps)       : Count = {dist_count:<5} (Expected = {expected_dist}) -> {status_dist}")
    except Exception as e:
        print(f"  districts (raw_ps)       : ERROR: {e}")
        all_matched = False

    print("\n===========================================")
    if all_matched:
        print("SUCCESS: All database tables seeded with exact counts and match expectations perfectly!")
    else:
        print("WARNING: Some record counts mismatch with expectations.")

if __name__ == "__main__":
    run_verification()
