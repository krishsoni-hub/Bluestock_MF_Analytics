import requests
import pandas as pd
import os

output_dir = os.path.join("data", "raw")

schemes = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

print("=== FETCHING LIVE NAV DATA FROM API ===")

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    print(f"Fetching: {name}...")
    
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            nav_list = data.get('data', [])
            
            if nav_list:
                df = pd.DataFrame(nav_list)
                df['scheme_code'] = code
                
                # Nayi file save ho rahi hai raw folder me
                file_path = os.path.join(output_dir, f"{name}_live_nav.csv")
                df.to_csv(file_path, index=False)
                print(f"-> Success! Saved to {file_path}")
            else:
                print("-> No data inside JSON.")
        else:
            print(f"-> Failed. Status: {response.status_code}")
    except Exception as e:
        print(f"-> Error: {e}")

print("\n=== API FETCH COMPLETE ===")