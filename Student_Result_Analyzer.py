import tkinter as tk
from tkinter import ttk, messagebox
import random

try:
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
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
BLUE   = "#2196f3"
FONT   = "Segoe UI"

SUBJECTS = ["Math", "Science", "English", "History", "Computer", "Physics"]

SAMPLE_STUDENTS = [
    {"name": "Ravi Anand",    "roll": "101"},
    {"name": "Priya Sharma",  "roll": "102"},
    {"name": "Amit Kumar",    "roll": "103"},
    {"name": "Neha Singh",    "roll": "104"},
    {"name": "Rahul Verma",   "roll": "105"},
    {"name": "Pooja Gupta",   "roll": "106"},
    {"name": "Arjun Patel",   "roll": "107"},
    {"name": "Sneha Rao",     "roll": "108"},
    {"name": "ravi anand ",     "roll": "109"},
]

def get_grade(marks):
    if marks >= 90: return "A+", GREEN
    if marks >= 80: return "A",  GREEN
    if marks >= 70: return "B",  BLUE
    if marks >= 60: return "C",  YELLOW
    if marks >= 50: return "D",  YELLOW
    return "F", RED

def get_status(avg):
    return ("Pass ✅", GREEN) if avg >= 50 else ("Fail ❌", RED)

class StudentAnalyzer:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("🎓 Student Result Analyzer")
        self.window.geometry("1050x680")
        self.window.resizable(False, False)
        self.window.configure(bg=BG)

        # Generate sample data
        self.students = []
        for s in SAMPLE_STUDENTS:
            marks = {sub: random.randint(35, 100) for sub in SUBJECTS}
            self.students.append({**s, "marks": marks})

        self._build_ui()
        self._load_table()

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.window, bg=PURPLE)
        hdr.pack(fill="x")
        tk.Label(hdr, text="🎓  Student Result Analyzer", font=(FONT, 15, "bold"),
                 bg=PURPLE, fg=WHITE).pack(side="left", padx=20, pady=12)
        tk.Label(hdr, text=f"Total Students: {len(self.students)}",
                 font=(FONT, 10), bg=PURPLE, fg=WHITE).pack(side="right", padx=20)

        # Body
        body = tk.Frame(self.window, bg=BG)
        body.pack(fill="both", expand=True, padx=15, pady=15)

        # Left panel
        left = tk.Frame(body, bg=BG)
        left.pack(side="left", fill="both", expand=True)

        # Add student form
        form = tk.Frame(left, bg=BG2, padx=15, pady=12)
        form.pack(fill="x", pady=(0, 12))

        tk.Label(form, text="Add Student", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 8))

        tk.Label(form, text="Name", font=(FONT, 9), bg=BG2, fg=GRAY).grid(row=1, column=0, sticky="w")
        self.name_entry = tk.Entry(form, font=(FONT, 10), bg=BG, fg=WHITE, bd=0,
                                    insertbackground=WHITE, width=14)
        self.name_entry.grid(row=1, column=1, padx=(5, 15), ipady=5)

        tk.Label(form, text="Roll No", font=(FONT, 9), bg=BG2, fg=GRAY).grid(row=1, column=2, sticky="w")
        self.roll_entry = tk.Entry(form, font=(FONT, 10), bg=BG, fg=WHITE, bd=0,
                                    insertbackground=WHITE, width=8)
        self.roll_entry.grid(row=1, column=3, padx=(5, 0), ipady=5)

        # Marks entries
        self.mark_entries = {}
        for i, sub in enumerate(SUBJECTS):
            tk.Label(form, text=sub, font=(FONT, 9), bg=BG2, fg=GRAY).grid(
                row=2 + i // 3, column=(i % 3) * 2, sticky="w", pady=3)
            e = tk.Entry(form, font=(FONT, 10), bg=BG, fg=WHITE, bd=0,
                         insertbackground=WHITE, width=6)
            e.grid(row=2 + i // 3, column=(i % 3) * 2 + 1, padx=(5, 15), ipady=4)
            self.mark_entries[sub] = e

        tk.Button(form, text="➕ Add Student", font=(FONT, 10, "bold"),
                  bg=GREEN, fg=WHITE, bd=0, cursor="hand2", padx=12, pady=7,
                  activebackground="#43a047", command=self._add_student).grid(
                      row=4, column=0, columnspan=2, pady=(10, 0), sticky="w")
        tk.Button(form, text="🗑 Clear All", font=(FONT, 10, "bold"),
                  bg=RED, fg=WHITE, bd=0, cursor="hand2", padx=12, pady=7,
                  activebackground="#e53935", command=self._clear_all).grid(
                      row=4, column=2, columnspan=2, pady=(10, 0), sticky="w")

        # Table
        tk.Label(left, text="Student Records", font=(FONT, 11, "bold"),
                 bg=BG, fg=WHITE).pack(anchor="w", pady=(0, 5))

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background=BG2, foreground=WHITE,
                        fieldbackground=BG2, rowheight=26, font=(FONT, 9))
        style.configure("Treeview.Heading", background=PURPLE,
                        foreground=WHITE, font=(FONT, 9, "bold"))
        style.map("Treeview", background=[("selected", PURPLE)])

        cols = ["Roll", "Name"] + SUBJECTS + ["Total", "Avg", "Grade", "Status"]
        self.tree = ttk.Treeview(left, columns=cols, show="headings", height=8)
        for col in cols:
            w = 55 if col in SUBJECTS else 70 if col in ["Roll","Grade","Status","Avg","Total"] else 100
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")
        self.tree.pack(fill="x")
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

        # Right panel
        right = tk.Frame(body, bg=BG2, width=300)
        right.pack(side="right", fill="y", padx=(15, 0))
        right.pack_propagate(False)

        tk.Label(right, text="📊 Analytics", font=(FONT, 11, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15, pady=(15, 8))

        # Class stats
        self.stat_labels = {}
        stats = [("Class Average", PURPLE), ("Highest Score", GREEN),
                 ("Lowest Score", RED), ("Pass Rate", YELLOW)]
        for name, color in stats:
            f = tk.Frame(right, bg=BG, padx=10, pady=8)
            f.pack(fill="x", padx=15, pady=3)
            tk.Label(f, text=name, font=(FONT, 8), bg=BG, fg=GRAY).pack(anchor="w")
            lbl = tk.Label(f, text="--", font=(FONT, 12, "bold"), bg=BG, fg=color)
            lbl.pack(anchor="w")
            self.stat_labels[name] = lbl

        tk.Frame(right, bg="#444", height=1).pack(fill="x", padx=15, pady=8)

        tk.Label(right, text="📈 Subject Avg Chart", font=(FONT, 10, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15, pady=(0, 5))

        if HAS_MPL:
            self.fig, self.ax = plt.subplots(figsize=(2.8, 2.5), facecolor=BG2)
            self.canvas = FigureCanvasTkAgg(self.fig, master=right)
            self.canvas.get_tk_widget().pack(padx=10, pady=5)
        else:
            tk.Label(right, text="pip install matplotlib", font=(FONT, 9),
                     bg=BG2, fg=GRAY).pack()

        tk.Frame(right, bg="#444", height=1).pack(fill="x", padx=15, pady=8)

        tk.Label(right, text="🏆 Top Performer", font=(FONT, 10, "bold"),
                 bg=BG2, fg=WHITE).pack(anchor="w", padx=15)
        self.top_label = tk.Label(right, text="--", font=(FONT, 11, "bold"),
                                   bg=BG2, fg=YELLOW)
        self.top_label.pack(anchor="w", padx=15, pady=5)

    def _load_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for s in self.students:
            total = sum(s["marks"].values())
            avg = total / len(SUBJECTS)
            grade, _ = get_grade(avg)
            status, _ = get_status(avg)
            self.tree.insert("", "end", values=(
                s["roll"], s["name"],
                *[s["marks"][sub] for sub in SUBJECTS],
                total, f"{avg:.1f}", grade, status
            ))
        self._update_stats()

    def _update_stats(self):
        if not self.students:
            return
        avgs = [sum(s["marks"].values()) / len(SUBJECTS) for s in self.students]
        class_avg = sum(avgs) / len(avgs)
        highest = max(avgs)
        lowest = min(avgs)
        pass_rate = sum(1 for a in avgs if a >= 50) / len(avgs) * 100
        top = self.students[avgs.index(highest)]

        self.stat_labels["Class Average"].config(text=f"{class_avg:.1f}%")
        self.stat_labels["Highest Score"].config(text=f"{highest:.1f}%")
        self.stat_labels["Lowest Score"].config(text=f"{lowest:.1f}%")
        self.stat_labels["Pass Rate"].config(text=f"{pass_rate:.1f}%")
        self.top_label.config(text=f"🥇 {top['name']}\n    Avg: {highest:.1f}%")

        if HAS_MPL:
            self.ax.clear()
            self.ax.set_facecolor(BG2)
            self.fig.patch.set_facecolor(BG2)
            sub_avgs = [sum(s["marks"][sub] for s in self.students) / len(self.students)
                        for sub in SUBJECTS]
            colors = [GREEN if a >= 70 else YELLOW if a >= 50 else RED for a in sub_avgs]
            bars = self.ax.bar(SUBJECTS, sub_avgs, color=colors, width=0.5)
            self.ax.set_ylim(0, 100)
            self.ax.tick_params(colors=GRAY, labelsize=7)
            for spine in self.ax.spines.values():
                spine.set_edgecolor("#333")
            self.ax.set_facecolor(BG2)
            plt.setp(self.ax.xaxis.get_majorticklabels(), rotation=30, fontsize=7)
            self.fig.tight_layout()
            self.canvas.draw()

    def _on_select(self, e):
        selected = self.tree.selection()
        if not selected:
            return
        vals = self.tree.item(selected[0])["values"]
        name = vals[1]
        student = next((s for s in self.students if s["name"] == name), None)
        if not student:
            return
        avg = sum(student["marks"].values()) / len(SUBJECTS)
        grade, gcolor = get_grade(avg)
        status, scolor = get_status(avg)
        messagebox.showinfo(f"📋 {name}'s Result",
            f"Roll No : {student['roll']}\n"
            f"Name    : {name}\n\n" +
            "\n".join(f"  {sub:<10}: {student['marks'][sub]}" for sub in SUBJECTS) +
            f"\n\nTotal   : {sum(student['marks'].values())}"
            f"\nAverage : {avg:.1f}%"
            f"\nGrade   : {grade}"
            f"\nStatus  : {status}")

    def _add_student(self):
        name = self.name_entry.get().strip().title()
        roll = self.roll_entry.get().strip()
        if not name or not roll:
            messagebox.showwarning("Missing", "Enter Name and Roll No!")
            return
        marks = {}
        for sub, entry in self.mark_entries.items():
            val = entry.get().strip()
            if not val:
                messagebox.showwarning("Missing", f"Enter marks for {sub}!")
                return
            try:
                m = int(val)
                if not 0 <= m <= 100:
                    raise ValueError
                marks[sub] = m
            except ValueError:
                messagebox.showerror("Invalid", f"Marks for {sub} must be 0-100!")
                return

        self.students.append({"name": name, "roll": roll, "marks": marks})
        self.name_entry.delete(0, "end")
        self.roll_entry.delete(0, "end")
        for e in self.mark_entries.values():
            e.delete(0, "end")
        self._load_table()

    def _clear_all(self):
        if messagebox.askyesno("Confirm", "Clear all student records?"):
            self.students.clear()
            self._load_table()

    def run(self):
        self.window.mainloop()

StudentAnalyzer().run()
