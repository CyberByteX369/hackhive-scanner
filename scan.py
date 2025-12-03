import requests
import json
import os

# The target username we want to scan (For now, we hardcode it or read from an input file)
# In a real scenario, you'd trigger this via API, but let's keep it simple.
TARGET = "shlokpurani" 

sites = {
    "GitHub": f"https://github.com/{TARGET}",
    "Instagram": f"https://www.instagram.com/{TARGET}/",
    "Wikipedia": f"https://en.wikipedia.org/wiki/User:{TARGET}"
}

results = {}

print(f"[*] Scanning for: {TARGET}")

for site, url in sites.items():
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            results[site] = "FOUND"
        else:
            results[site] = "NOT FOUND"
    except:
        results[site] = "ERROR"

# Save results to a JSON file
with open("data.json", "w") as f:
    json.dump(results, f)

print("[+] Scan Complete. Data saved to data.json")