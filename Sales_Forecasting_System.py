import tkinter as tk
from tkinter import ttk, messagebox
import random
from datetime import datetime, timedelta

try:
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    import numpy as np
    HAS_MPL = True
except ImportError:
    HAS_MPL = False

BG     = "#1e1e2e"
BG2    = "#2a2a3e"
PURPLE = "#6c63ff"
WHITE  = "#ffffff"
GRAY   = "#888888"
GREEN  = "#4caf50"
RED    = "#f44336"
YELLOW = "#ffc107"
FONT   = "Segoe UI"

PRODUCTS = ["Laptop", "Mobile", "Tablet", "Headphones", "Smartwatch", "Camera"]

def generate_sales(months=12, base=50000, trend=2000, noise=8000):
    data = []
    date = datetime.now() - timedelta(days=30 * months)
    for i in range(months):
        val = base + trend * i + random.randint(-noise, noise)
        data.append({"date": date + timedelta(days=30 * i), "sales": max(val, 5000)})
    return data

def forecast(data, periods=6):
    if not HAS_MPL:
        return []
    sales = np.array([d["sales"] for d in data])
    x = np.arange(len(sales))
    coeffs = np.polyfit(x, sales, 1)
    future = []
    last_date = data[-1]["date"]
    for i in range(1, periods + 1):
        val = coeffs[0] * (len(sales) + i) + coeffs[1] + random.randint(-3000, 3000)
        future.append({"date": last_date + timedelta(days=30 * i), "sales": max(val, 5000)})
    return future

class SalesForecast:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("📈 Sales Forecasting System")
        self.window.geometry("1050x680")
        self.window.resizable(False, False)
        self.window.configure(bg=BG)
        self.sales_data = {}
        for p in PRODUCTS:
            self.sales_data[p] = generate_sales(12, random.randint(30000, 80000),
                                                 random.randint(1000, 4000))
        self._build_ui()
        self._update()

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.window, bg=PURPLE)
        hdr.pack(fill="x")
        tk.Label(hdr, text="📈  Sales Forecasting System", font=(FONT, 15, "bold"),
                 bg=PURPLE, fg=WHITE).pack(side="left", padx=20, pady=12)
        tk.Label(hdr, text=f"📅 {datetime.now().strftime('%B %Y')}",
                 font=(FONT, 10), bg=PURPLE, fg=WHITE).pack(side="right", padx=20)

        # Body
        body = tk.Frame(self.window, bg=BG)
        body.pack(fill="both", expand=True, padx=15, pady=15)

        # Left controls
        left = tk.Frame(body, bg=BG2, width=220)
        left.pack(side="left", fill="y", padx=(0, 15))
        left.pack_propagate(False)

        tk.Label(left, text="Controls", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15, pady=(15, 10))

        tk.Label(left, text="Select Product", font=(FONT, 9), bg=BG2, fg=GRAY).pack(anchor="w", padx=15)
        self.product_var = tk.StringVar(value=PRODUCTS[0])
        cb = ttk.Combobox(left, values=PRODUCTS, textvariable=self.product_var,
                          font=(FONT, 10), state="readonly", width=18)
        cb.pack(padx=15, pady=(3, 12), fill="x")
        cb.bind("<<ComboboxSelected>>", lambda e: self._update())

        tk.Label(left, text="Forecast Months", font=(FONT, 9), bg=BG2, fg=GRAY).pack(anchor="w", padx=15)
        self.forecast_var = tk.IntVar(value=6)
        slider_f = tk.Frame(left, bg=BG2)
        slider_f.pack(fill="x", padx=15)
        tk.Scale(slider_f, from_=1, to=12, orient="horizontal", variable=self.forecast_var,
                 bg=BG2, fg=WHITE, troughcolor=BG, highlightthickness=0,
                 activebackground=PURPLE, length=160, showvalue=False,
                 command=lambda e: self._update()).pack(side="left")
        self.f_label = tk.Label(slider_f, text="6", font=(FONT, 11, "bold"),
                                 bg=BG2, fg=PURPLE, width=3)
        self.f_label.pack(side="left")

        tk.Frame(left, bg="#444", height=1).pack(fill="x", padx=15, pady=12)

        # Stats cards
        tk.Label(left, text="Statistics", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15, pady=(0, 8))

        self.stat_labels = {}
        stats = [("Total Sales", PURPLE), ("Avg Monthly", GREEN),
                 ("Best Month", YELLOW), ("Growth", GREEN)]
        for name, color in stats:
            f = tk.Frame(left, bg=BG, padx=10, pady=8)
            f.pack(fill="x", padx=15, pady=3)
            tk.Label(f, text=name, font=(FONT, 8), bg=BG, fg=GRAY).pack(anchor="w")
            lbl = tk.Label(f, text="--", font=(FONT, 11, "bold"), bg=BG, fg=color)
            lbl.pack(anchor="w")
            self.stat_labels[name] = lbl

        tk.Frame(left, bg="#444", height=1).pack(fill="x", padx=15, pady=12)

        # Table
        tk.Label(left, text="Monthly Data", font=(FONT, 10, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15, pady=(0, 5))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=BG, foreground=WHITE,
                        fieldbackground=BG, rowheight=22, font=(FONT, 8))
        style.configure("Treeview.Heading", background=PURPLE,
                        foreground=WHITE, font=(FONT, 8, "bold"))

        self.tree = ttk.Treeview(left, columns=("Month", "Sales"), show="headings", height=8)
        self.tree.heading("Month", text="Month")
        self.tree.heading("Sales", text="Sales (₹)")
        self.tree.column("Month", width=80, anchor="center")
        self.tree.column("Sales", width=90, anchor="center")
        self.tree.pack(padx=10, pady=(0, 10), fill="x")

        # Right chart
        right = tk.Frame(body, bg=BG)
        right.pack(side="right", fill="both", expand=True)

        if HAS_MPL:
            self.fig, self.ax = plt.subplots(figsize=(7.5, 5), facecolor="#0f0f1a")
            self.canvas = FigureCanvasTkAgg(self.fig, master=right)
            self.canvas.get_tk_widget().pack(fill="both", expand=True)
        else:
            tk.Label(right, text="Install matplotlib & numpy\npip install matplotlib numpy",
                     font=(FONT, 13), bg=BG, fg=GRAY).pack(expand=True)

    def _update(self):
        product = self.product_var.get()
        periods = self.forecast_var.get()
        self.f_label.config(text=str(periods))
        data = self.sales_data[product]
        future = forecast(data, periods)

        # Stats
        total = sum(d["sales"] for d in data)
        avg = total / len(data)
        best = max(data, key=lambda x: x["sales"])
        growth = ((data[-1]["sales"] - data[0]["sales"]) / data[0]["sales"]) * 100

        self.stat_labels["Total Sales"].config(text=f"₹{total:,.0f}")
        self.stat_labels["Avg Monthly"].config(text=f"₹{avg:,.0f}")
        self.stat_labels["Best Month"].config(text=best["date"].strftime("%b %Y"))
        self.stat_labels["Growth"].config(
            text=f"{'▲' if growth >= 0 else '▼'} {abs(growth):.1f}%",
            fg=GREEN if growth >= 0 else RED)

        # Table
        for row in self.tree.get_children():
            self.tree.delete(row)
        for d in data[-8:]:
            self.tree.insert("", "end", values=(
                d["date"].strftime("%b %Y"), f"₹{d['sales']:,.0f}"))

        # Chart
        if not HAS_MPL:
            return

        self.ax.clear()
        self.ax.set_facecolor("#0f0f1a")
        self.fig.patch.set_facecolor("#0f0f1a")

        dates = [d["date"] for d in data]
        sales = [d["sales"] for d in data]
        f_dates = [d["date"] for d in future]
        f_sales = [d["sales"] for d in future]

        self.ax.plot(dates, sales, color="#6c63ff", linewidth=2.5,
                     marker="o", markersize=5, label="Actual Sales")
        self.ax.fill_between(dates, sales, alpha=0.15, color="#6c63ff")

        if future:
            self.ax.plot(f_dates, f_sales, color="#ffc107", linewidth=2,
                         linestyle="--", marker="o", markersize=5, label="Forecast")
            self.ax.fill_between(f_dates, f_sales, alpha=0.1, color="#ffc107")
            self.ax.axvline(x=dates[-1], color="#444", linestyle="--", linewidth=1)

        self.ax.set_title(f"{product} — Sales Forecast", color=WHITE,
                          fontsize=13, fontweight="bold", pad=15)
        self.ax.set_xlabel("Month", color=GRAY, fontsize=9)
        self.ax.set_ylabel("Sales (₹)", color=GRAY, fontsize=9)
        self.ax.tick_params(colors=GRAY, labelsize=8)
        self.ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
        self.ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        plt.setp(self.ax.xaxis.get_majorticklabels(), rotation=30)
        for spine in self.ax.spines.values():
            spine.set_edgecolor("#333")
        self.ax.grid(color="#222", linestyle="--", linewidth=0.5)
        self.ax.legend(facecolor=BG2, edgecolor="#444", labelcolor=WHITE, fontsize=9)
        self.fig.tight_layout()
        self.canvas.draw()

    def run(self):
        self.window.mainloop()

SalesForecast().run()
