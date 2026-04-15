import tkinter as tk
from tkinter import ttk, messagebox
import json, os, datetime, random

USERS_FILE = "data_users.json"
SUBJECTS_FILE = "data_subjects.json"

def _load(f):
    if not os.path.exists(f): return {}
    txt = open(f).read().strip()
    return json.loads(txt) if txt else {}

def _save(f, d): open(f,"w").write(json.dumps(d, indent=2))
def load_users():    return _load(USERS_FILE)
def save_users(u):   _save(USERS_FILE, u)
def load_subjects(): return _load(SUBJECTS_FILE)
def save_subjects(s):_save(SUBJECTS_FILE, s)
def today():     return str(datetime.date.today())
def yesterday(): return str(datetime.date.today()-datetime.timedelta(days=1))

class App(tk.Tk):
    BG, CARD, ACC, FG, SUB, BTN, GOLD = "#1a1a2e","#16213e","#e94560","#eaeaea","#8892a4","#0f3460","#ffd166"
    FONT, H1, H2, BRAND = ("Segoe UI",10),("Segoe UI",16,"bold"),("Segoe UI",12,"bold"),("Segoe UI",22,"bold")

    def __init__(self):
        super().__init__()
        self.title("Streak Quest"); self.geometry("520x620")
        self.resizable(False,False); self.configure(bg=self.BG)
        self.username = None; self._style(); self.show_login()

    def _style(self):
        s = ttk.Style(self); s.theme_use("clam")
        s.configure(".", background=self.BG, foreground=self.FG, font=self.FONT)
        for name, cfg in [
            ("TFrame",           {"background":self.BG}),
            ("Card.TFrame",      {"background":self.CARD}),
            ("TLabel",           {"background":self.BG, "foreground":self.FG, "font":self.FONT}),
            ("H1.TLabel",        {"background":self.BG, "foreground":self.FG, "font":self.H1}),
            ("H2.TLabel",        {"background":self.CARD,"foreground":self.FG, "font":self.H2}),
            ("Sub.TLabel",       {"background":self.BG, "foreground":self.SUB,"font":self.FONT}),
            ("TEntry",           {"fieldbackground":"#0f3460","foreground":self.FG,"insertcolor":self.FG,"font":self.FONT}),
            ("TButton",          {"background":self.BTN,"foreground":self.FG,"font":("Segoe UI",10,"bold"),"padding":6}),
            ("Red.TButton",      {"background":self.ACC,"foreground":"#fff","font":("Segoe UI",10,"bold"),"padding":6}),
            ("Treeview",         {"background":self.CARD,"fieldbackground":self.CARD,"foreground":self.FG,"font":self.FONT,"rowheight":28}),
            ("Treeview.Heading", {"background":self.BTN,"foreground":self.FG,"font":("Segoe UI",10,"bold")}),
        ]: s.configure(name, **cfg)
        s.map("TButton",  background=[("active",self.ACC)])
        s.map("Red.TButton", background=[("active","#c73652")])
        s.map("Treeview", background=[("selected",self.ACC)])

    def _clear(self): [w.destroy() for w in self.winfo_children()]
    def _entry(self, p, show=None): return ttk.Entry(p, show=show, style="TEntry")
    def _btn(self, p, text, cmd, style="TButton", **kw): return ttk.Button(p, text=text, command=cmd, style=style, **kw)

    def _header(self, title, back):
        f = ttk.Frame(self, padding=(16,12,16,0)); f.pack(fill="x")
        self._btn(f,"← Back",back).pack(side="left")
        ttk.Label(f,text=title,style="H1.TLabel").pack(side="left",padx=12)
        tk.Frame(self,bg=self.ACC,height=2).pack(fill="x",padx=16,pady=(6,0))

    def _dialog(self, title, fields):
        dlg = tk.Toplevel(self); dlg.title(title)
        dlg.configure(bg=self.BG); dlg.grab_set(); dlg.resizable(False,False)
        entries = []
        for lbl, default in fields:
            ttk.Label(dlg,text=lbl,background=self.BG,foreground=self.FG,font=self.FONT).pack(anchor="w",padx=20,pady=(10,0))
            e = ttk.Entry(dlg); e.insert(0,default); e.pack(fill="x",padx=20,pady=2); entries.append(e)
        result = []
        def ok(): result.extend([e.get() for e in entries]); dlg.destroy()
        bf = ttk.Frame(dlg); bf.pack(pady=14,padx=20,fill="x")
        self._btn(bf,"Save",ok).pack(side="right",padx=(4,0))
        self._btn(bf,"Cancel",dlg.destroy,style="Red.TButton").pack(side="right")
        dlg.wait_window(); return result if result else None

    # Login / Register
    def show_login(self):
        self._clear(); f = ttk.Frame(self,padding=40); f.pack(expand=True)
        tk.Label(f,text="🔥 Streak Quest",font=self.BRAND,bg=self.BG,fg=self.GOLD).pack(pady=(0,4))
        tk.Frame(f,bg=self.ACC,height=2).pack(fill="x",pady=(2,20))
        ttk.Label(f,text="Study. Streak. Succeed.",style="Sub.TLabel").pack(pady=(0,24))
        for lbl, attr, kw in [("Username","_uname",{}),("Password","_pwd",{"show":"•"})]:
            ttk.Label(f,text=lbl).pack(anchor="w")
            e = self._entry(f,**kw); e.pack(fill="x",pady=(2,10)); setattr(self,attr,e)
        self._btn(f,"Login",self._do_login).pack(fill="x",pady=4)
        self._btn(f,"Register",self._do_register).pack(fill="x",pady=4)

    def _do_login(self):
        u,p = self._uname.get().strip(), self._pwd.get().strip()
        users = load_users()
        if u not in users or users[u]["password"]!=p:
            messagebox.showerror("Error","Invalid username or password."); return
        last = users[u]["last_login"]; t,y = today(),yesterday()
        if last==y: users[u]["streak"]+=1
        elif last!=t: users[u]["streak"]=1
        users[u]["last_login"]=t; save_users(users)
        self.username=u; self.show_home()

    def _do_register(self):
        u,p = self._uname.get().strip(), self._pwd.get().strip()
        if not u or not p: messagebox.showerror("Error","Fields cannot be empty."); return
        users = load_users()
        if u in users: messagebox.showerror("Error","Username already exists."); return
        users[u]={"password":p,"streak":0,"last_login":None}; save_users(users)
        messagebox.showinfo("Success",f"Account '{u}' created! You can now log in.")

    # Home
    def show_home(self):
        self._clear(); users=load_users(); streak=users[self.username]["streak"]
        top=ttk.Frame(self,padding=(20,14,20,0)); top.pack(fill="x")
        ttk.Label(top,text=f"Hi, {self.username}!",style="H1.TLabel").pack(side="left")
        tk.Label(top,text="Streak Quest",font=("Segoe UI",11,"bold"),bg=self.BG,fg=self.GOLD).pack(side="right",pady=4)
        tk.Frame(self,bg=self.ACC,height=2).pack(fill="x",padx=20)
        b=tk.Frame(self,bg=self.BG); b.pack(pady=(16,4))
        card=tk.Frame(b,bg=self.CARD); card.pack(ipadx=28,ipady=12)
        tk.Frame(card,bg=self.GOLD,height=4).pack(fill="x")
        inner=tk.Frame(card,bg=self.CARD); inner.pack(padx=20,pady=(8,10))
        tk.Label(inner,text="🔥",font=("Segoe UI",36),bg=self.CARD,fg=self.GOLD).pack(side="left",padx=(0,10))
        nf=tk.Frame(inner,bg=self.CARD); nf.pack(side="left")
        tk.Label(nf,text=str(streak),font=("Segoe UI",42,"bold"),bg=self.CARD,fg=self.GOLD).pack(anchor="w")
        tk.Label(nf,text="day streak",font=("Segoe UI",11),bg=self.CARD,fg=self.SUB).pack(anchor="w")
        c=ttk.Frame(self,padding=(30,10,30,10)); c.pack(expand=True)
        for txt,cmd in [("📚  Manage Subjects",self.show_subjects),("❓  Manage Questions",self.show_pick_subject_for_questions),
                        ("▶   Start Review",self.show_review_picker),("🚪  Logout",self._logout)]:
            self._btn(c,txt,cmd).pack(fill="x",pady=6,ipady=6)

    def _logout(self): self.username=None; self.show_login()

    # Subjects
    def show_subjects(self):
        self._clear(); self._header("📚 Subjects",self.show_home)
        subs=load_subjects().get(self.username,{})
        frame=ttk.Frame(self,style="Card.TFrame",padding=10); frame.pack(fill="both",expand=True,padx=20,pady=10)
        tree=ttk.Treeview(frame,columns=("q",),show="headings",selectmode="browse")
        tree.heading("q",text="Subject  [Questions]"); tree.column("q",anchor="w")
        tree.pack(fill="both",expand=True); self._refresh_subjects(subs,tree)
        bf=ttk.Frame(self,padding=(20,0,20,16)); bf.pack(fill="x")
        self._entry_subject=self._entry(bf); self._entry_subject.pack(side="left",expand=True,fill="x",padx=(0,8))
        self._btn(bf,"Add",lambda:self._add_subject(tree)).pack(side="left",padx=(0,4))
        self._btn(bf,"Delete",lambda:self._del_subject(tree),style="Red.TButton").pack(side="left")

    def _refresh_subjects(self,subs,tree):
        tree.delete(*tree.get_children())
        for name,qs in subs.items(): tree.insert("","end",iid=name,values=(f"{name}  [{len(qs)} question(s)]",))

    def _add_subject(self,tree):
        name=self._entry_subject.get().strip()
        if not name: messagebox.showerror("Error","Name cannot be empty."); return
        subs=load_subjects(); u=subs.setdefault(self.username,{})
        if name in u: messagebox.showerror("Error","Subject already exists."); return
        u[name]=[]; save_subjects(subs); self._entry_subject.delete(0,"end"); self._refresh_subjects(u,tree)

    def _del_subject(self,tree):
        sel=tree.selection()
        if not sel: messagebox.showwarning("Select","Please select a subject."); return
        if not messagebox.askyesno("Delete",f"Delete '{sel[0]}' and all its questions?"): return
        subs=load_subjects(); del subs[self.username][sel[0]]; save_subjects(subs)
        self._refresh_subjects(subs[self.username],tree)

    # Questions
    def show_pick_subject_for_questions(self):
        self._clear(); self._header("❓ Pick Subject",self.show_home)
        subs=load_subjects().get(self.username,{})
        if not subs: ttk.Label(self,text="No subjects yet. Add one first!").pack(pady=30); return
        f=ttk.Frame(self,padding=20); f.pack(expand=True)
        for name in subs: self._btn(f,f"📂  {name}",lambda n=name:self.show_questions(n)).pack(fill="x",pady=4,ipady=4)

    def show_questions(self,sub):
        self._clear(); self._header(f"❓ {sub}",self.show_pick_subject_for_questions)
        subs=load_subjects(); qs=subs[self.username][sub]
        frame=ttk.Frame(self,style="Card.TFrame",padding=8); frame.pack(fill="both",expand=True,padx=20,pady=8)
        tree=ttk.Treeview(frame,columns=("t","q"),show="headings",selectmode="browse")
        tree.heading("t",text="Type"); tree.column("t",width=70,anchor="center")
        tree.heading("q",text="Question"); tree.column("q",anchor="w")
        tree.pack(fill="both",expand=True); self._q_subj=sub; self._refresh_questions(qs,tree)
        bf=ttk.Frame(self,padding=(20,0,20,16)); bf.pack(fill="x")
        self._btn(bf,"+ Fill Blank",lambda:self._add_fill(sub,tree)).pack(side="left",padx=(0,4))
        self._btn(bf,"+ MCQ",lambda:self._add_mcq(sub,tree)).pack(side="left",padx=(0,4))
        self._btn(bf,"Edit",lambda:self._edit_question(sub,tree)).pack(side="left",padx=(0,4))
        self._btn(bf,"Delete",lambda:self._del_question(sub,tree),style="Red.TButton").pack(side="left")

    def _refresh_questions(self,qs,tree):
        tree.delete(*tree.get_children())
        for i,q in enumerate(qs): tree.insert("","end",iid=str(i),values=("Fill" if q["type"]=="fill" else "MCQ",q["question"]))

    def _save_q(self,sub,qs,tree):
        subs=load_subjects(); subs[self.username][sub]=qs; save_subjects(subs); self._refresh_questions(qs,tree)

    def _add_fill(self,sub,tree):
        d=self._dialog("Add Fill-in-the-Blank",[("Question (use ___ for blank)",""),("Answer","")])
        if not d: return
        q,a=d
        if not q or not a: messagebox.showerror("Error","Fields cannot be empty."); return
        subs=load_subjects(); qs=subs[self.username][sub]
        qs.append({"type":"fill","question":q,"answer":a}); self._save_q(sub,qs,tree)

    def _add_mcq(self,sub,tree):
        d=self._dialog("Add MCQ",[("Question",""),("Choice A",""),("Choice B",""),("Choice C",""),("Choice D",""),("Correct (A/B/C/D)","")])
        if not d: return
        question,a,b,c,dd,correct=d; correct=correct.strip().upper()
        if not all([question,a,b,c,dd]) or correct not in "ABCD" or len(correct)!=1:
            messagebox.showerror("Error","Fill all fields and enter A, B, C, or D."); return
        subs=load_subjects(); qs=subs[self.username][sub]
        qs.append({"type":"mcq","question":question,"choices":[a,b,c,dd],"answer":correct}); self._save_q(sub,qs,tree)

    def _del_question(self,sub,tree):
        sel=tree.selection()
        if not sel: messagebox.showwarning("Select","Please select a question."); return
        subs=load_subjects(); qs=subs[self.username][sub]
        if not messagebox.askyesno("Delete","Delete this question?"): return
        qs.pop(int(sel[0])); self._save_q(sub,qs,tree)

    def _edit_question(self,sub,tree):
        sel=tree.selection()
        if not sel: messagebox.showwarning("Select","Please select a question."); return
        subs=load_subjects(); qs=subs[self.username][sub]; q=qs[int(sel[0])]
        if q["type"]=="fill":
            d=self._dialog("Edit Fill-in-the-Blank",[("Question (use ___ for blank)",q["question"]),("Answer",q["answer"])])
            if not d: return
            qt,a=d
            if not qt or not a: messagebox.showerror("Error","Fields cannot be empty."); return
            q["question"],q["answer"]=qt,a
        else:
            d=self._dialog("Edit MCQ",[("Question",q["question"]),("Choice A",q["choices"][0]),("Choice B",q["choices"][1]),
                                       ("Choice C",q["choices"][2]),("Choice D",q["choices"][3]),("Correct (A/B/C/D)",q["answer"])])
            if not d: return
            question,a,b,c,dd,correct=d; correct=correct.strip().upper()
            if not all([question,a,b,c,dd]) or correct not in "ABCD" or len(correct)!=1:
                messagebox.showerror("Error","Fill all fields and enter A, B, C, or D."); return
            q["question"],q["choices"],q["answer"]=question,[a,b,c,dd],correct
        qs[int(sel[0])]=q; self._save_q(sub,qs,tree)

    # Review
    def show_review_picker(self):
        self._clear(); self._header("▶ Start Review",self.show_home)
        subs=load_subjects().get(self.username,{})
        if not subs: ttk.Label(self,text="No subjects yet.").pack(pady=30); return
        f=ttk.Frame(self,padding=20); f.pack(expand=True)
        for name,qs in subs.items():
            b=self._btn(f,f"📖  {name}  [{len(qs)} question(s)]",lambda n=name:self.run_review(n))
            b.pack(fill="x",pady=4,ipady=4)
            if not qs: b.state(["disabled"])

    def run_review(self,sub):
        subs=load_subjects(); qs=subs[self.username][sub][:]
        if not qs: return
        for q in qs:
            if q["type"]=="mcq":
                correct_text=q["choices"][ord(q["answer"])-ord("A")]
                random.shuffle(q["choices"])
                q["answer"]=["A","B","C","D"][q["choices"].index(correct_text)]
        self._review_qs=qs; self._review_idx=0; self._review_score=0; self._review_subj=sub
        self._show_question()

    def _show_question(self):
        self._clear(); qs=self._review_qs; idx=self._review_idx; total=len(qs)
        if idx>=total: self._show_result(); return
        q=qs[idx]
        self._header(f"Review: {self._review_subj}  ({idx+1}/{total})",self.show_review_picker)
        cf=ttk.Frame(self,style="Card.TFrame",padding=24); cf.pack(fill="both",expand=True,padx=20,pady=12)
        ttk.Label(cf,text="Fill-in-the-Blank" if q["type"]=="fill" else "Multiple Choice",style="H2.TLabel",foreground=self.SUB).pack(anchor="w",pady=(0,8))
        ttk.Label(cf,text=q["question"],style="H2.TLabel",wraplength=420).pack(anchor="w",pady=(0,14))
        if q["type"]=="fill":
            self._ans_var=tk.StringVar()
            e=ttk.Entry(cf,textvariable=self._ans_var); e.pack(fill="x",pady=4); e.focus()
            self._btn(cf,"Submit",lambda:self._check_fill(q)).pack(pady=8)
            self.bind("<Return>",lambda _:self._check_fill(q))
        else:
            self._ans_var=tk.StringVar(value="")
            for i,ch in enumerate(q["choices"]):
                ttk.Radiobutton(cf,text=f"{['A','B','C','D'][i]}. {ch}",variable=self._ans_var,value=["A","B","C","D"][i]).pack(anchor="w",pady=2)
            self._btn(cf,"Submit",lambda:self._check_mcq(q)).pack(pady=10)

    def _check_fill(self,q):
        self.unbind("<Return>"); ans=self._ans_var.get().strip()
        correct=ans.lower()==q["answer"].lower()
        if correct: self._review_score+=1
        self._show_feedback(correct,q["answer"])

    def _check_mcq(self,q):
        ans=self._ans_var.get()
        if not ans: messagebox.showwarning("Choose","Please select an answer."); return
        correct=ans==q["answer"]
        if correct: self._review_score+=1
        full_ans=f"{q['answer']}. {q['choices'][['A','B','C','D'].index(q['answer'])]}"
        self._show_feedback(correct,full_ans)

    def _show_feedback(self,correct,correct_ans):
        self._clear(); qs=self._review_qs; idx=self._review_idx; total=len(qs)
        self._header(f"Review: {self._review_subj}  ({idx+1}/{total})",self.show_review_picker)
        cf=ttk.Frame(self,style="Card.TFrame",padding=30); cf.pack(fill="both",expand=True,padx=20,pady=12)
        if correct:
            ttk.Label(cf,text="✓  Correct!",font=("Segoe UI",18,"bold"),background=self.CARD,foreground="#4caf50").pack(pady=20)
        else:
            ttk.Label(cf,text="✗  Wrong",font=("Segoe UI",18,"bold"),background=self.CARD,foreground=self.ACC).pack(pady=(20,8))
            ttk.Label(cf,text=f"Answer: {correct_ans}",style="H2.TLabel").pack()
        self._review_idx+=1
        self._btn(cf,"Next Question" if self._review_idx<total else "See Results",self._show_question).pack(pady=20,ipadx=10,ipady=6)

    def _show_result(self):
        self._clear(); s,t=self._review_score,len(self._review_qs)
        self._header("Results",self.show_home)
        cf=ttk.Frame(self,style="Card.TFrame",padding=30); cf.pack(fill="both",expand=True,padx=20,pady=12)
        pct=int(s/t*100)
        ttk.Label(cf,text="🎉" if s==t else "👍" if pct>=50 else "📖",font=("Segoe UI",42),background=self.CARD).pack(pady=(10,4))
        ttk.Label(cf,text=f"{s} / {t}",font=("Segoe UI",28,"bold"),background=self.CARD,foreground=self.FG).pack()
        ttk.Label(cf,text="Perfect score!" if s==t else "Good job! Keep it up." if pct>=50 else "Keep studying!",style="H2.TLabel").pack(pady=8)
        self._btn(cf,"Back to Home",self.show_home).pack(pady=16,ipadx=10,ipady=6)

App().mainloop()