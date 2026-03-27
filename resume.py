import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import webbrowser
import os

BG     = "#1e1e2e"
BG2    = "#2a2a3e"
PURPLE = "#6c63ff"
WHITE  = "#ffffff"
GRAY   = "#888888"
GREEN  = "#4caf50"
FONT   = "Segoe UI"

class ResumeBuilder:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("📄 Resume Builder")
        self.window.geometry("900x700")
        self.window.resizable(False, False)
        self.window.configure(bg=BG)
        self._build_ui()

    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.window, bg=PURPLE)
        hdr.pack(fill="x")
        tk.Label(hdr, text="📄  Resume Builder", font=(FONT, 15, "bold"),
                 bg=PURPLE, fg=WHITE).pack(side="left", padx=20, pady=12)
        tk.Button(hdr, text="🚀 Generate Resume", font=(FONT, 10, "bold"),
                  bg=WHITE, fg=PURPLE, bd=0, cursor="hand2", padx=15, pady=6,
                  activebackground="#eee", command=self._generate).pack(side="right", padx=20, pady=8)

        # Notebook tabs
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=BG2, foreground=GRAY,
                        font=(FONT, 10), padding=[15, 8])
        style.map("TNotebook.Tab", background=[("selected", PURPLE)],
                  foreground=[("selected", WHITE)])

        nb = ttk.Notebook(self.window)
        nb.pack(fill="both", expand=True, padx=15, pady=15)

        # Tab 1 — Personal Info
        t1 = tk.Frame(nb, bg=BG)
        nb.add(t1, text="👤 Personal Info")
        self._personal_tab(t1)

        # Tab 2 — Education
        t2 = tk.Frame(nb, bg=BG)
        nb.add(t2, text="🎓 Education")
        self._education_tab(t2)

        # Tab 3 — Experience
        t3 = tk.Frame(nb, bg=BG)
        nb.add(t3, text="💼 Experience")
        self._experience_tab(t3)

        # Tab 4 — Skills & Projects
        t4 = tk.Frame(nb, bg=BG)
        nb.add(t4, text="🛠️ Skills & Projects")
        self._skills_tab(t4)

    def _label_entry(self, parent, label, row, col=0, width=25, colspan=1):
        tk.Label(parent, text=label, font=(FONT, 9), bg=BG, fg=GRAY).grid(
            row=row, column=col, sticky="w", pady=4, padx=(0, 8))
        e = tk.Entry(parent, font=(FONT, 10), bg=BG2, fg=WHITE, bd=0,
                     insertbackground=WHITE, width=width)
        e.grid(row=row, column=col+1, sticky="w", ipady=6, padx=(0, 20), columnspan=colspan)
        return e

    def _personal_tab(self, parent):
        f = tk.Frame(parent, bg=BG, padx=20, pady=20)
        f.pack(fill="both", expand=True)

        tk.Label(f, text="Personal Information", font=(FONT, 12, "bold"),
                 bg=BG, fg=WHITE).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        self.p_name    = self._label_entry(f, "Full Name *",    1, 0)
        self.p_title   = self._label_entry(f, "Job Title *",    2, 0)
        self.p_email   = self._label_entry(f, "Email *",        3, 0)
        self.p_phone   = self._label_entry(f, "Phone *",        4, 0)
        self.p_location= self._label_entry(f, "Location",       5, 0)
        self.p_linkedin= self._label_entry(f, "LinkedIn URL",   6, 0, width=35)
        self.p_github  = self._label_entry(f, "GitHub URL",     7, 0, width=35)

        tk.Label(f, text="Profile Summary *", font=(FONT, 9), bg=BG, fg=GRAY).grid(
            row=8, column=0, sticky="nw", pady=(10, 0))
        self.p_summary = scrolledtext.ScrolledText(f, font=(FONT, 10), bg=BG2, fg=WHITE,
                                                    bd=0, width=55, height=4,
                                                    insertbackground=WHITE)
        self.p_summary.grid(row=8, column=1, columnspan=3, pady=(10, 0), ipady=4)

        # Pre-fill with Ravi's data
        self.p_name.insert(0, "Ravi Anand")
        self.p_title.insert(0, "Civil Engineer | Aspiring Data Analyst")
        self.p_email.insert(0, "ravianand@email.com")
        self.p_phone.insert(0, "+91 XXXXX XXXXX")
        self.p_location.insert(0, "India")
        self.p_linkedin.insert(0, "linkedin.com/in/ravianand")
        self.p_github.insert(0, "github.com/ravianand")
        self.p_summary.insert("1.0", "B.Tech Civil Engineering graduate with a strong passion for data analysis. Skilled in SQL, Python, and Excel. Seeking opportunities to leverage analytical skills in data-driven roles.")

    def _education_tab(self, parent):
        f = tk.Frame(parent, bg=BG, padx=20, pady=20)
        f.pack(fill="both", expand=True)

        tk.Label(f, text="Education Details", font=(FONT, 12, "bold"),
                 bg=BG, fg=WHITE).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        tk.Label(f, text="— Education 1 —", font=(FONT, 10, "bold"),
                 bg=BG, fg=PURPLE).grid(row=1, column=0, columnspan=4, sticky="w", pady=(0, 8))
        self.e1_degree  = self._label_entry(f, "Degree *",      2, 0)
        self.e1_school  = self._label_entry(f, "Institution *", 3, 0, width=35)
        self.e1_year    = self._label_entry(f, "Year",          4, 0, width=15)
        self.e1_score   = self._label_entry(f, "Score/CGPA",    5, 0, width=15)

        tk.Label(f, text="— Education 2 —", font=(FONT, 10, "bold"),
                 bg=BG, fg=PURPLE).grid(row=6, column=0, columnspan=4, sticky="w", pady=(15, 8))
        self.e2_degree  = self._label_entry(f, "Degree",        7, 0)
        self.e2_school  = self._label_entry(f, "Institution",   8, 0, width=35)
        self.e2_year    = self._label_entry(f, "Year",          9, 0, width=15)
        self.e2_score   = self._label_entry(f, "Score/CGPA",   10, 0, width=15)

        self.e1_degree.insert(0, "B.Tech — Civil Engineering")
        self.e1_school.insert(0, "Your University Name")
        self.e1_year.insert(0, "2019 — 2023")
        self.e1_score.insert(0, "7.5 CGPA")

    def _experience_tab(self, parent):
        f = tk.Frame(parent, bg=BG, padx=20, pady=20)
        f.pack(fill="both", expand=True)

        tk.Label(f, text="Work Experience", font=(FONT, 12, "bold"),
                 bg=BG, fg=WHITE).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 15))

        tk.Label(f, text="— Experience 1 —", font=(FONT, 10, "bold"),
                 bg=BG, fg=PURPLE).grid(row=1, column=0, columnspan=4, sticky="w", pady=(0, 8))
        self.x1_role    = self._label_entry(f, "Job Title *",   2, 0)
        self.x1_company = self._label_entry(f, "Company *",     3, 0, width=30)
        self.x1_period  = self._label_entry(f, "Period",        4, 0, width=20)

        tk.Label(f, text="Description", font=(FONT, 9), bg=BG, fg=GRAY).grid(
            row=5, column=0, sticky="nw", pady=(8, 0))
        self.x1_desc = scrolledtext.ScrolledText(f, font=(FONT, 10), bg=BG2, fg=WHITE,
                                                  bd=0, width=50, height=3,
                                                  insertbackground=WHITE)
        self.x1_desc.grid(row=5, column=1, columnspan=3, pady=(8, 0))

        tk.Label(f, text="— Experience 2 —", font=(FONT, 10, "bold"),
                 bg=BG, fg=PURPLE).grid(row=6, column=0, columnspan=4, sticky="w", pady=(15, 8))
        self.x2_role    = self._label_entry(f, "Job Title",     7, 0)
        self.x2_company = self._label_entry(f, "Company",       8, 0, width=30)
        self.x2_period  = self._label_entry(f, "Period",        9, 0, width=20)

        self.x1_role.insert(0, "Professional Role")
        self.x1_company.insert(0, "Current Company")
        self.x1_period.insert(0, "2023 — Present")
        self.x1_desc.insert("1.0", "Analyzing project data and generating reports. Using Excel for data tracking. Coordinating with cross-functional teams.")

    def _skills_tab(self, parent):
        f = tk.Frame(parent, bg=BG, padx=20, pady=20)
        f.pack(fill="both", expand=True)

        tk.Label(f, text="Skills & Projects", font=(FONT, 12, "bold"),
                 bg=BG, fg=WHITE).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 15))

        tk.Label(f, text="Technical Skills *\n(comma separated)", font=(FONT, 9),
                 bg=BG, fg=GRAY).grid(row=1, column=0, sticky="nw", pady=4)
        self.skills_text = scrolledtext.ScrolledText(f, font=(FONT, 10), bg=BG2, fg=WHITE,
                                                      bd=0, width=50, height=3,
                                                      insertbackground=WHITE)
        self.skills_text.grid(row=1, column=1, pady=4, ipady=4)

        tk.Label(f, text="Projects *\n(one per line)", font=(FONT, 9),
                 bg=BG, fg=GRAY).grid(row=2, column=0, sticky="nw", pady=(12, 4))
        self.projects_text = scrolledtext.ScrolledText(f, font=(FONT, 10), bg=BG2, fg=WHITE,
                                                        bd=0, width=50, height=5,
                                                        insertbackground=WHITE)
        self.projects_text.grid(row=2, column=1, pady=(12, 4))

        tk.Label(f, text="Certifications\n(one per line)", font=(FONT, 9),
                 bg=BG, fg=GRAY).grid(row=3, column=0, sticky="nw", pady=(12, 4))
        self.certs_text = scrolledtext.ScrolledText(f, font=(FONT, 10), bg=BG2, fg=WHITE,
                                                     bd=0, width=50, height=3,
                                                     insertbackground=WHITE)
        self.certs_text.grid(row=3, column=1, pady=(12, 4))

        self.skills_text.insert("1.0", "SQL, Python, Microsoft Excel, Data Analysis, Database Management, Pandas, NumPy, Problem Solving")
        self.projects_text.insert("1.0", "Library Management System — SQL, MySQL\nHospital Management Database — SQL, PostgreSQL\nData Analysis Dashboard — Python, Pandas, Matplotlib\nSQL Data Query Projects — SQL, Joins, Aggregations")
        self.certs_text.insert("1.0", "SQL for Data Analysis — Udemy\nPython for Data Science — Coursera")

    def _generate(self):
        name     = self.p_name.get().strip()
        title    = self.p_title.get().strip()
        email    = self.p_email.get().strip()
        phone    = self.p_phone.get().strip()
        if not name or not title or not email or not phone:
            messagebox.showwarning("Missing", "Please fill Name, Title, Email and Phone!")
            return

        location = self.p_location.get().strip()
        linkedin = self.p_linkedin.get().strip()
        github   = self.p_github.get().strip()
        summary  = self.p_summary.get("1.0", "end").strip()

        e1d = self.e1_degree.get().strip()
        e1s = self.e1_school.get().strip()
        e1y = self.e1_year.get().strip()
        e1sc= self.e1_score.get().strip()
        e2d = self.e2_degree.get().strip()
        e2s = self.e2_school.get().strip()
        e2y = self.e2_year.get().strip()
        e2sc= self.e2_score.get().strip()

        x1r = self.x1_role.get().strip()
        x1c = self.x1_company.get().strip()
        x1p = self.x1_period.get().strip()
        x1desc = self.x1_desc.get("1.0", "end").strip()
        x2r = self.x2_role.get().strip()
        x2c = self.x2_company.get().strip()
        x2p = self.x2_period.get().strip()

        skills   = [s.strip() for s in self.skills_text.get("1.0", "end").strip().split(",") if s.strip()]
        projects = [p.strip() for p in self.projects_text.get("1.0", "end").strip().split("\n") if p.strip()]
        certs    = [c.strip() for c in self.certs_text.get("1.0", "end").strip().split("\n") if c.strip()]

        skills_html   = "".join(f'<span class="skill-tag">{s}</span>' for s in skills)
        projects_html = "".join(f'<li>{p}</li>' for p in projects)
        certs_html    = "".join(f'<li>{c}</li>' for c in certs)

        edu2_html = f"""
        <div class="item">
            <div class="item-header"><span class="item-title">{e2d}</span><span class="item-date">{e2y}</span></div>
            <div class="item-sub">{e2s} {f'| {e2sc}' if e2sc else ''}</div>
        </div>""" if e2d else ""

        exp2_html = f"""
        <div class="item">
            <div class="item-header"><span class="item-title">{x2r}</span><span class="item-date">{x2p}</span></div>
            <div class="item-sub">{x2c}</div>
        </div>""" if x2r else ""

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<title>{name} — Resume</title>
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ font-family:'Segoe UI',sans-serif; background:#f0f2f5; color:#333; }}
  .page {{ max-width:850px; margin:30px auto; background:#fff; box-shadow:0 4px 20px rgba(0,0,0,0.1); }}
  .header {{ background:linear-gradient(135deg,#6c63ff,#a78bfa); color:#fff; padding:40px; }}
  .header h1 {{ font-size:2.2rem; font-weight:800; margin-bottom:6px; }}
  .header h2 {{ font-size:1rem; font-weight:400; opacity:0.9; margin-bottom:16px; }}
  .contact-row {{ display:flex; flex-wrap:wrap; gap:16px; font-size:0.85rem; opacity:0.9; }}
  .contact-row span {{ display:flex; align-items:center; gap:5px; }}
  .body {{ display:grid; grid-template-columns:1fr 1.4fr; }}
  .left {{ background:#f8f7ff; padding:30px 25px; }}
  .right {{ padding:30px 25px; }}
  .section {{ margin-bottom:28px; }}
  .section-title {{ font-size:0.75rem; font-weight:700; text-transform:uppercase;
                    letter-spacing:2px; color:#6c63ff; border-bottom:2px solid #6c63ff;
                    padding-bottom:6px; margin-bottom:14px; }}
  .summary {{ font-size:0.88rem; line-height:1.7; color:#555; }}
  .skill-tag {{ display:inline-block; background:#ede9fe; color:#6c63ff; padding:4px 10px;
                border-radius:20px; font-size:0.78rem; font-weight:600; margin:3px; }}
  .item {{ margin-bottom:16px; }}
  .item-header {{ display:flex; justify-content:space-between; align-items:center; }}
  .item-title {{ font-weight:700; font-size:0.95rem; color:#222; }}
  .item-date {{ font-size:0.78rem; color:#6c63ff; font-weight:600; background:#ede9fe;
                padding:2px 8px; border-radius:10px; }}
  .item-sub {{ font-size:0.82rem; color:#777; margin:3px 0 6px; }}
  .item-desc {{ font-size:0.83rem; color:#555; line-height:1.6; }}
  ul {{ padding-left:18px; }}
  ul li {{ font-size:0.85rem; color:#555; margin-bottom:5px; line-height:1.5; }}
  @media print {{ body{{background:#fff}} .page{{box-shadow:none; margin:0}} }}
</style>
</head>
<body>
<div class="page">
  <div class="header">
    <h1>{name}</h1>
    <h2>{title}</h2>
    <div class="contact-row">
      <span>📧 {email}</span>
      <span>📞 {phone}</span>
      {'<span>📍 ' + location + '</span>' if location else ''}
      {'<span>🔗 ' + linkedin + '</span>' if linkedin else ''}
      {'<span>💻 ' + github + '</span>' if github else ''}
    </div>
  </div>
  <div class="body">
    <div class="left">
      <div class="section">
        <div class="section-title">Profile</div>
        <p class="summary">{summary}</p>
      </div>
      <div class="section">
        <div class="section-title">Skills</div>
        {skills_html}
      </div>
      <div class="section">
        <div class="section-title">Education</div>
        <div class="item">
          <div class="item-header">
            <span class="item-title">{e1d}</span>
            <span class="item-date">{e1y}</span>
          </div>
          <div class="item-sub">{e1s} {'| ' + e1sc if e1sc else ''}</div>
        </div>
        {edu2_html}
      </div>
      {'<div class="section"><div class="section-title">Certifications</div><ul>' + certs_html + '</ul></div>' if certs else ''}
    </div>
    <div class="right">
      <div class="section">
        <div class="section-title">Work Experience</div>
        <div class="item">
          <div class="item-header">
            <span class="item-title">{x1r}</span>
            <span class="item-date">{x1p}</span>
          </div>
          <div class="item-sub">{x1c}</div>
          <div class="item-desc">{x1desc}</div>
        </div>
        {exp2_html}
      </div>
      <div class="section">
        <div class="section-title">Projects</div>
        <ul>{projects_html}</ul>
      </div>
    </div>
  </div>
</div>
</body>
</html>"""

        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resume_output.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

        webbrowser.open(f"file:///{path}")
        messagebox.showinfo("✅ Done!", f"Resume generated!\nSaved as: resume_output.html\n\nUse Ctrl+P in browser to save as PDF.")

    def run(self):
        self.window.mainloop()

ResumeBuilder().run()
