from pathlib import Path

import requests
import xmltodict
import json
import tkinter as tk
from tkinter import messagebox

XML_URL = "https://www.national-lottery.co.uk/results/euromillions/draw-history/xml"

def fetch_xml(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)",
        "Accept": "application/xml, text/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-GB,en;q=0.9",
        "Referer": "https://www.national-lottery.co.uk/results/euromillions/draw-history",
        "Connection": "keep-alive",
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.text

def main():
    try:
        xml_data = fetch_xml(XML_URL)
        parsed_dict = xmltodict.parse(xml_data)
        json_data = json.dumps(parsed_dict, indent=2)

 # Save to Desktop instead of app directory
        desktop_path = Path.home() / "Desktop" / "euromillions_draws.json"

        with open(desktop_path, "w", encoding="utf-8") as f:
            f.write(json_data)


        messagebox.showinfo("Success", "JSON file created successfully!")
    except Exception as e:
        messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    main()