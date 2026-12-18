from __future__ import annotations
import json, threading
from datetime import datetime
from pathlib import Path
import tkinter.filedialog as fd
import customtkinter as ctk
from core.integrity import load_manifest
from core.scanner import scan_folder
from core.malware import defender_available, run_defender_scan
from database.db import Database
from utils.config import DB_PATH, REPORT_DIR

ctk.set_appearance_mode("dark"); ctk.set_default_color_theme("dark-blue")

class Fixora(ctk.CTk):
    def __init__(self):
        super().__init__(); self.title("FIXORA — Universal Troubleshooter"); self.geometry("1080x700"); self.minsize(900,600)
        self.db=Database(DB_PATH); self.folder=None; self.manifest=None
        self.grid_columnconfigure(1, weight=1); self.grid_rowconfigure(0, weight=1)
        nav=ctk.CTkFrame(self, width=210, corner_radius=0, fg_color="#081225"); nav.grid(row=0,column=0,sticky="nsew"); nav.grid_propagate(False)
        ctk.CTkLabel(nav,text="FIXORA",font=ctk.CTkFont(size=30,weight="bold"),text_color="#6ea8ff").pack(pady=(35,4)); ctk.CTkLabel(nav,text="WINDOWS TROUBLESHOOTER",font=ctk.CTkFont(size=10)).pack(pady=(0,30))
        for label in ["Dashboard","Scan Center","Malware Scanner","File Repair","Reports","Scan History","Settings","About Fixora"]: ctk.CTkButton(nav,text=label,anchor="w",fg_color="transparent",hover_color="#15284c",command=self.show_dashboard).pack(fill="x",padx=15,pady=3)
        self.page=ctk.CTkFrame(self,fg_color="#050914",corner_radius=0); self.page.grid(row=0,column=1,sticky="nsew"); self.show_dashboard()
    def clear(self):
        for x in self.page.winfo_children(): x.destroy()
    def show_dashboard(self):
        self.clear(); ctk.CTkLabel(self.page,text="System overview",font=ctk.CTkFont(size=28,weight="bold")).pack(anchor="w",padx=35,pady=(35,5))
        ctk.CTkLabel(self.page,text="Secure, manifest-based diagnostics for your software and games.",text_color="#9caecc").pack(anchor="w",padx=35,pady=(0,25))
        row=ctk.CTkFrame(self.page,fg_color="transparent"); row.pack(fill="x",padx=30)
        for title,value,color in [("DEFENDER", "READY" if defender_available() else "UNAVAILABLE", "#58d68d"), ("LAST SCAN", "—", "#6ea8ff"),("FILES SCANNED","—","#b58cff"),("ISSUES","—","#ffbf69")]:
            card=ctk.CTkFrame(row,fg_color="#0c1830",corner_radius=16); card.pack(side="left",expand=True,fill="both",padx=6); ctk.CTkLabel(card,text=title,text_color="#9caecc").pack(pady=(18,4)); ctk.CTkLabel(card,text=value,font=ctk.CTkFont(size=18,weight="bold"),text_color=color).pack(pady=(0,18))
        ctk.CTkLabel(self.page,text="Actions",font=ctk.CTkFont(size=18,weight="bold")).pack(anchor="w",padx=35,pady=(32,10))
        actions=ctk.CTkFrame(self.page,fg_color="transparent"); actions.pack(fill="x",padx=30)
        for name,cmd in [("QUICK SCAN",self.choose_and_scan),("FULL SCAN",self.choose_and_scan),("MALWARE CHECK",self.defender),("LOAD MANIFEST",self.choose_manifest)]: ctk.CTkButton(actions,text=name,height=48,command=cmd).pack(side="left",padx=6)
        self.status=ctk.CTkTextbox(self.page,height=260,fg_color="#091326"); self.status.pack(fill="both",expand=True,padx=35,pady=25); self.log("Ready. Load a trusted manifest to enable authoritative missing-file and integrity results.")
    def log(self,msg): self.status.insert("end",f"[{datetime.now():%H:%M:%S}] {msg}\n"); self.status.see("end")
    def choose_manifest(self):
        path=fd.askopenfilename(filetypes=[("JSON manifest","*.json")]);
        if path:
            try: self.manifest=load_manifest(path); self.log(f"Trusted manifest loaded: {len(self.manifest)} files.")
            except Exception as e: self.log(f"Manifest rejected: {e}")
    def choose_and_scan(self):
        self.folder=fd.askdirectory() or None
        if self.folder: threading.Thread(target=self.scan,daemon=True).start()
    def scan(self):
        self.after(0,lambda:self.log(f"Scanning {self.folder}…"))
        try:
            result=scan_folder(self.folder,self.manifest,lambda n,p: self.after(0,lambda: self.log(f"Scanning: {p}") if n%100==0 else None))
            report=json.dumps(result.to_dict(),indent=2); out=REPORT_DIR/f"scan-{datetime.now():%Y%m%d-%H%M%S}.json"; out.write_text(report,encoding="utf-8"); self.db.save_scan(result.root,result.files_scanned,len(result.issues),report)
            self.after(0,lambda:self.log(f"Scan complete: {result.files_scanned} files, {len(result.issues)} issues. Report: {out}"))
        except Exception as e: self.after(0,lambda:self.log(f"Scan failed: {e}"))
    def defender(self):
        def work():
            self.after(0,lambda:self.log("Starting Microsoft Defender quick scan…")); code,output=run_defender_scan(); self.after(0,lambda:self.log(f"Defender finished (code {code}): {output or 'No output returned'}"))
        threading.Thread(target=work,daemon=True).start()
if __name__ == "__main__": Fixora().mainloop()
