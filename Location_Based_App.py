import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import json
import webbrowser

BG     = "#1e1e2e"
BG2    = "#2a2a3e"
PURPLE = "#6c63ff"
WHITE  = "#ffffff"
GRAY   = "#888888"
GREEN  = "#4caf50"
YELLOW = "#ffc107"
FONT   = "Segoe UI"

def fetch(url):
    with urllib.request.urlopen(url, timeout=10) as r:
        return json.loads(r.read())

class LocationApp:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("📍 Location Based App")
        self.window.geometry("700x620")
        self.window.resizable(False, False)
        self.window.configure(bg=BG)
        self._build_ui()

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.window, bg=PURPLE)
        hdr.pack(fill="x")
        tk.Label(hdr, text="📍  Location Based App", font=(FONT, 15, "bold"),
                 bg=PURPLE, fg=WHITE).pack(side="left", padx=20, pady=12)

        # Search bar
        search = tk.Frame(self.window, bg=BG, pady=15)
        search.pack(fill="x", padx=25)
        tk.Label(search, text="Enter IP Address (leave blank for your location):",
                 font=(FONT, 9), bg=BG, fg=GRAY).pack(anchor="w", pady=(0, 5))
        row = tk.Frame(search, bg=BG)
        row.pack(fill="x")
        self.ip_var = tk.StringVar()
        tk.Entry(row, textvariable=self.ip_var, font=(FONT, 12),
                 bg=BG2, fg=WHITE, bd=0, insertbackground=WHITE,
                 width=30).pack(side="left", ipady=10, padx=(0, 10))
        tk.Button(row, text="🔍 Search", font=(FONT, 10, "bold"),
                  bg=PURPLE, fg=WHITE, bd=0, cursor="hand2", padx=15, pady=10,
                  activebackground="#5a52e0", command=self._search).pack(side="left")
        tk.Button(row, text="📡 My Location", font=(FONT, 10, "bold"),
                  bg=GREEN, fg=WHITE, bd=0, cursor="hand2", padx=15, pady=10,
                  activebackground="#43a047", command=self._my_location).pack(side="left", padx=(8, 0))

        # Info cards
        self.cards_frame = tk.Frame(self.window, bg=BG)
        self.cards_frame.pack(fill="x", padx=25, pady=(0, 15))

        self.card_data = {}
        card_info = [
            ("🌍 Country",   "country"),
            ("🏙️ City",      "city"),
            ("📮 Region",    "region"),
            ("🕐 Timezone",  "timezone"),
            ("📡 ISP",       "isp"),
            ("🌐 IP Address","query"),
        ]

        for i, (label, key) in enumerate(card_info):
            f = tk.Frame(self.cards_frame, bg=BG2, padx=15, pady=12)
            f.grid(row=i // 3, column=i % 3, padx=6, pady=6, sticky="nsew")
            self.cards_frame.columnconfigure(i % 3, weight=1)
            tk.Label(f, text=label, font=(FONT, 9), bg=BG2, fg=GRAY).pack(anchor="w")
            val = tk.Label(f, text="--", font=(FONT, 12, "bold"), bg=BG2, fg=WHITE)
            val.pack(anchor="w")
            self.card_data[key] = val

        # Coordinates
        coord_frame = tk.Frame(self.window, bg=BG2, padx=20, pady=15)
        coord_frame.pack(fill="x", padx=25, pady=(0, 15))

        tk.Label(coord_frame, text="📌 Coordinates", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", pady=(0, 10))

        row2 = tk.Frame(coord_frame, bg=BG2)
        row2.pack(fill="x")

        self.lat_label = tk.Label(row2, text="Latitude: --", font=(FONT, 11),
                                   bg=BG2, fg=PURPLE)
        self.lat_label.pack(side="left", padx=(0, 30))
        self.lon_label = tk.Label(row2, text="Longitude: --", font=(FONT, 11),
                                   bg=BG2, fg=PURPLE)
        self.lon_label.pack(side="left")

        self.map_btn = tk.Button(coord_frame, text="🗺️ Open in Google Maps",
                                  font=(FONT, 10, "bold"), bg=PURPLE, fg=WHITE,
                                  bd=0, cursor="hand2", padx=15, pady=8,
                                  activebackground="#5a52e0", state="disabled",
                                  command=self._open_map)
        self.map_btn.pack(anchor="w", pady=(12, 0))

        # Extra info
        extra = tk.Frame(self.window, bg=BG2, padx=20, pady=15)
        extra.pack(fill="x", padx=25, pady=(0, 15))

        tk.Label(extra, text="🔎 Additional Info", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", pady=(0, 10))

        self.extra_labels = {}
        extra_fields = [("ZIP Code", "zip"), ("Currency", "currency"), ("Country Code", "countryCode")]
        for label, key in extra_fields:
            row3 = tk.Frame(extra, bg=BG2)
            row3.pack(fill="x", pady=3)
            tk.Label(row3, text=f"{label}:", font=(FONT, 9), bg=BG2, fg=GRAY, width=14, anchor="w").pack(side="left")
            lbl = tk.Label(row3, text="--", font=(FONT, 10, "bold"), bg=BG2, fg=YELLOW)
            lbl.pack(side="left")
            self.extra_labels[key] = lbl

        # Status
        self.status = tk.Label(self.window, text="Enter an IP or click 'My Location'",
                                font=(FONT, 9), bg=BG, fg=GRAY)
        self.status.pack(pady=(0, 10))

        self.lat = None
        self.lon = None

    def _search(self):
        ip = self.ip_var.get().strip()
        if not ip:
            messagebox.showwarning("Input", "Please enter an IP address!")
            return
        self._fetch_location(ip)

    def _my_location(self):
        self._fetch_location("")

    def _fetch_location(self, ip):
        try:
            self.status.config(text="Fetching location...", fg=YELLOW)
            self.window.update()
            url = f"http://ip-api.com/json/{ip}" if ip else "http://ip-api.com/json/"
            data = fetch(url)

            if data.get("status") == "fail":
                messagebox.showerror("Error", f"Could not find location for: {ip}")
                self.status.config(text="Failed to fetch location", fg="#f44336")
                return

            self.card_data["country"].config(text=data.get("country", "--"))
            self.card_data["city"].config(text=data.get("city", "--"))
            self.card_data["region"].config(text=data.get("regionName", "--"))
            self.card_data["timezone"].config(text=data.get("timezone", "--"))
            self.card_data["isp"].config(text=data.get("isp", "--"))
            self.card_data["query"].config(text=data.get("query", "--"))

            self.lat = data.get("lat")
            self.lon = data.get("lon")
            self.lat_label.config(text=f"Latitude: {self.lat}")
            self.lon_label.config(text=f"Longitude: {self.lon}")
            self.map_btn.config(state="normal")

            self.extra_labels["zip"].config(text=data.get("zip", "--"))
            self.extra_labels["currency"].config(text="--")
            self.extra_labels["countryCode"].config(text=data.get("countryCode", "--"))

            self.status.config(text=f"✅ Location found: {data.get('city')}, {data.get('country')}", fg=GREEN)

        except Exception as e:
            messagebox.showerror("Error", f"Could not fetch location.\n{e}")
            self.status.config(text="Error fetching location", fg="#f44336")

    def _open_map(self):
        if self.lat and self.lon:
            webbrowser.open(f"https://www.google.com/maps?q={self.lat},{self.lon}")

    def run(self):
        self.window.mainloop()

LocationApp().run()
