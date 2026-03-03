import tkinter as tk
from tkinter import ttk, messagebox
from logic import Diagnostician, PatientManager
from report_generator import ReportGenerator
import os
from datetime import datetime

class MedicalApp:
    def __init__(self, root):
        self.root = root
        self.root.title("نظام دعم القرار الطبي (Medical Decision Support System)")
        self.root.geometry("1000x750")
        
        # Initialize Logic
        self.diagnostician = Diagnostician()
        self.patient_manager = PatientManager()
        self.report_generator = ReportGenerator()
        self.all_symptoms = self.diagnostician.get_all_symptoms()
        
        # Load Assets
        self.assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        self.icon_doctor = self._load_image("icon_doctor.png", (120, 120))
        self.icon_stethoscope = self._load_image("icon_stethoscope.png", (64, 64))
        self.icon_medicine = self._load_image("icon_medicine.png", (80, 80))
        self.icon_heart = self._load_image("icon_heart.png", (50, 50))

        self._setup_styles()
        self._setup_ui()
        
    def _load_image(self, filename, size):
        path = os.path.join(self.assets_dir, filename)
        if not os.path.exists(path):
             return None
             
        try:
            from PIL import Image, ImageTk
            img = Image.open(path)
            img = img.resize(size, Image.Resampling.LANCZOS)
            return ImageTk.PhotoImage(img)
        except ImportError:
            # Fallback for PNG without PIL
            try:
                img = tk.PhotoImage(file=path)
                # Estimate subsample factor assume ~1024px source
                factor = int(1024 / size[0]) 
                if factor < 1: factor = 1
                return img.subsample(factor, factor)
            except Exception as e:
                print(f"Fallback load failed for {filename}: {e}")
                return None
        except Exception as e:
            print(f"Error loading image {filename}: {e}")
            return None

    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        primary_blue = "#007bff"
        dark_blue = "#0056b3"
        soft_pink = "#ffc2d1" 
        hot_pink = "#e83e8c"
        white = "#ffffff"
        light_bg = "#f0f4f8"
        
        self.root.configure(bg=light_bg)
        
        # Standard configs
        style.configure("TFrame", background=light_bg)
        style.configure("TLabel", background=light_bg, foreground="#2c3e50", font=("Segoe UI", 11))
        
        # Button Styling
        style.configure("TButton", 
                        background=primary_blue, 
                        foreground=white, 
                        font=("Segoe UI", 10, "bold"), 
                        borderwidth=0,
                        focuscolor=dark_blue)
        style.map("TButton", 
                  background=[('active', dark_blue), ('pressed', hot_pink)])
        
        # Notebook (Tabs) Styling
        style.configure("TNotebook", background=light_bg)
        style.configure("TNotebook.Tab", 
                        padding=[15, 8], 
                        font=("Segoe UI", 11, "bold"),
                        background="#e0e0e0",
                        foreground="#555")
        style.map("TNotebook.Tab", 
                  background=[("selected", primary_blue)], 
                  foreground=[("selected", white)],
                  expand=[("selected", [1, 1, 1, 0])])
        
        # Custom styles
        style.configure("Header.TLabel", font=("Segoe UI", 22, "bold"), foreground=primary_blue, background=light_bg)
        style.configure("SubHeader.TLabel", font=("Segoe UI", 14, "bold"), foreground="#e83e8c", background=light_bg)
        
        style.configure("Card.TFrame", background=white)
        style.configure("Card.TLabel", background=white)
        style.configure("Card.TCheckbutton", background=white, font=("Segoe UI", 10))
        
    def _setup_ui(self):
        # Top Header Bar
        top_bar = ttk.Frame(self.root)
        top_bar.pack(fill=tk.X, padx=20, pady=10)
        
        if self.icon_stethoscope:
            ttk.Label(top_bar, image=self.icon_stethoscope).pack(side=tk.LEFT)
            
        ttk.Label(top_bar, text="نظام دعم القرار الطبي", style="Header.TLabel").pack(side=tk.RIGHT)

        # Main Tab Control
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=(0, 20))
        
        # Tab 1: Diagnosis
        self.tab_diagnosis = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_diagnosis, text="   التشخيص (Diagnosis)   ")
        self._build_diagnosis_tab()
        
        # Tab 2: Records
        self.tab_records = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_records, text="   سجل المرضى (Records)   ")
        self._build_records_tab()
        
    def _build_diagnosis_tab(self):
        container = ttk.Frame(self.tab_diagnosis)
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # --- Right Side: Inputs ---
        right_frame = ttk.Frame(container)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Patient Info Card
        info_card = ttk.LabelFrame(right_frame, text=" معلومات المريض ", padding=15)
        info_card.pack(fill=tk.X, pady=(0, 15))
        
        grid_frame = ttk.Frame(info_card)
        grid_frame.pack(fill=tk.X)
        
        # Name
        ttk.Label(grid_frame, text=":الاسم").grid(row=0, column=2, sticky=tk.E, padx=5, pady=5)
        self.name_var = tk.StringVar()
        ttk.Entry(grid_frame, textvariable=self.name_var, justify=tk.RIGHT, font=("Segoe UI", 10)).grid(row=0, column=0, columnspan=2, sticky=tk.EW, padx=5, pady=5)
        
        # Age
        ttk.Label(grid_frame, text=":العمر").grid(row=1, column=2, sticky=tk.E, padx=5, pady=5)
        self.age_var = tk.StringVar()
        ttk.Entry(grid_frame, textvariable=self.age_var, justify=tk.RIGHT, width=10).grid(row=1, column=1, sticky=tk.E, padx=5, pady=5)
        
        # Gender
        ttk.Label(grid_frame, text=":الجنس").grid(row=2, column=2, sticky=tk.E, padx=5, pady=5)
        self.gender_var = tk.StringVar(value="ذكر")
        ttk.Combobox(grid_frame, textvariable=self.gender_var, values=["ذكر", "أنثى"], state="readonly", justify=tk.RIGHT, width=10).grid(row=2, column=1, sticky=tk.E, padx=5, pady=5)
        
        # Symptoms Card
        sym_card_frame = ttk.Frame(right_frame)
        sym_card_frame.pack(fill=tk.BOTH, expand=True)
        
        # Medicine Icon integration
        if self.icon_medicine:
            ttk.Label(sym_card_frame, image=self.icon_medicine).pack(side=tk.RIGHT, padx=(0, 10))

        sym_card = ttk.LabelFrame(sym_card_frame, text=" قائمة الأعراض ", padding=15)
        sym_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        symptom_scroll = ttk.Scrollbar(sym_card)
        symptom_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.symptoms_listbox = tk.Listbox(sym_card, selectmode=tk.MULTIPLE, yscrollcommand=symptom_scroll.set, 
                                           height=10, justify=tk.RIGHT, font=("Segoe UI", 11),
                                           bg="#ffffff", activestyle="none", highlightthickness=0, bd=1, relief="solid")
        self.symptoms_listbox.pack(fill=tk.BOTH, expand=True)
        symptom_scroll.config(command=self.symptoms_listbox.yview)
        
        for s in self.all_symptoms:
            self.symptoms_listbox.insert(tk.END, s)
            
        # Action Button
        analyze_btn = ttk.Button(right_frame, text="تحليل الأعراض وحفظ السجل  ➜", command=self.analyze)
        analyze_btn.pack(fill=tk.X, pady=15)

        # --- Left Side: Results ---
        left_frame = ttk.Frame(container)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 20))
        
        # Doctor Icon
        if self.icon_doctor:
            icon_container = ttk.Frame(left_frame)
            icon_container.pack(fill=tk.X, pady=(0, 10))
            ttk.Label(icon_container, image=self.icon_doctor).pack(anchor=tk.CENTER)

        # Results Box
        res_labelframe = ttk.LabelFrame(left_frame, text=" التقرير والتشخيص ", padding=15)
        res_labelframe.pack(fill=tk.BOTH, expand=True)
        
        # Heart Icon in results
        if self.icon_heart:
             ttk.Label(res_labelframe, image=self.icon_heart).pack(anchor=tk.NE, padx=5, pady=5)

        self.result_text = tk.Text(res_labelframe, state=tk.DISABLED, font=("Segoe UI", 11), wrap=tk.WORD, 
                                   bg="#f8f9fa", bd=0, padx=10, pady=10)
        self.result_text.pack(fill=tk.BOTH, expand=True)
        self.result_text.tag_configure("right", justify='right')
        self.result_text.tag_configure("header", font=("Segoe UI", 12, "bold"), foreground="#007bff", justify='right')
        self.result_text.tag_configure("recommendation", foreground="#d63384", justify='right')

    def _build_records_tab(self):
        container = ttk.Frame(self.tab_records)
        container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Toolbar
        toolbar = ttk.Frame(container)
        toolbar.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Button(toolbar, text=" ↻ تحديث", command=self.load_records, width=10).pack(side=tk.RIGHT, padx=5)
        ttk.Button(toolbar, text="📄 تصدير PDF/HTML", command=self.export_record).pack(side=tk.LEFT, padx=5)
        
        # Treeview
        columns = ("date", "name", "age", "diagnosis")
        
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.configure("Treeview", font=("Segoe UI", 10), rowheight=25)
        
        self.tree = ttk.Treeview(container, columns=columns, show="headings")
        
        self.tree.heading("date", text="التاريخ")
        self.tree.heading("name", text="المريض")
        self.tree.heading("age", text="العمر")
        self.tree.heading("diagnosis", text="التشخيص")
        
        self.tree.column("date", width=150, anchor=tk.CENTER)
        self.tree.column("name", width=200, anchor=tk.E)
        self.tree.column("age", width=80, anchor=tk.CENTER)
        self.tree.column("diagnosis", width=300, anchor=tk.E)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(container, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.load_records()

    def analyze(self):
        # Validation
        name = self.name_var.get().strip()
        age = self.age_var.get().strip()
        if not name or not age:
            messagebox.showwarning("بيانات ناقصة", "يرجى إدخال اسم المريض والعمر للمتابعة.")
            return
            
        selected_indices = self.symptoms_listbox.curselection()
        if not selected_indices:
            messagebox.showwarning("بيانات ناقصة", "يرجى اختيار عرض واحد على الأقل من القائمة.")
            return
            
        symptoms = [self.symptoms_listbox.get(i) for i in selected_indices]
        
        # Logic
        results = self.diagnostician.diagnose(symptoms)
        
        # Display Logic
        self.result_text.config(state=tk.NORMAL)
        self.result_text.delete(1.0, tk.END)
        
        self.result_text.insert(tk.END, f"المريض: {name} ({age} سنة)\n", "header")
        self.result_text.insert(tk.END, f"تاريخ الكشف: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n", "right")
        self.result_text.insert(tk.END, "-"*40 + "\n\n", "right")
        
        diagnosis_summary = "غير محدد"
        
        if not results:
             self.result_text.insert(tk.END, "لم يتم العثور على تشخيص مطابق للأعراض.\n", "right")
        else:
            # Pick top result for summary
            if results[0]['probability'] > 0:
                diagnosis_summary = results[0]['name']
            
            for res in results:
                if res['probability'] > 0:
                    prob = f"%{res['probability']:.1f}"
                    self.result_text.insert(tk.END, f"• {res['name']} ({prob})\n", "header")
                    self.result_text.insert(tk.END, f"  التوصية: {res['recommendation']}\n\n", "recommendation")

        self.result_text.config(state=tk.DISABLED)
        
        # Save
        record = {
            "name": name,
            "age": age,
            "gender": self.gender_var.get(),
            "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "symptoms": symptoms,
            "diagnosis": results,
            "diagnosis_summary": diagnosis_summary
        }
        self.patient_manager.save_patient(record)
        self.load_records()
        
        # Switch focus to indicate success? Or just popup
        messagebox.showinfo("تم الحفظ", "تم تحليل البيانات وحفظ ملف المريض بنجاح.")

    def load_records(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        records = self.patient_manager.get_all_patients()
        # Enumerate to allow reverse access by index if needed, but better to just use index matching
        # But we want to display newest first
        
        # To keep index mapping correct for export:
        # We will iterate raw list to insert, but export needs careful index mapping.
        # Simplest: Insert with IID = index in original list
        
        for i, rec in enumerate(records):
            diagnosis_text = rec.get("diagnosis_summary", "")
            if not diagnosis_text and rec.get("diagnosis"):
                 if rec["diagnosis"] and rec["diagnosis"][0]['probability'] > 0:
                     diagnosis_text = rec["diagnosis"][0]['name']
            if not diagnosis_text: diagnosis_text = "N/A"
            
            # Store in tree
            self.tree.insert("", 0, iid=str(i), values=(rec.get("date"), rec.get("name"), rec.get("age"), diagnosis_text)) 
            # Note: insert at 0 reverses the order visually :)

    def export_record(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("تصدير", "الرجاء تحديد سجل من القائمة لتصديره.")
            return
            
        iid = int(selected[0])
        records = self.patient_manager.get_all_patients()
        
        if 0 <= iid < len(records):
            filepath = self.report_generator.generate_report(records[iid])
            # Optional: messagebox.showinfo("نجاح", f"تم فتح التقرير: {filepath}")
        else:
            messagebox.showerror("خطأ", "حدث خطأ أثناء استرجاع بيانات السجل.")

if __name__ == "__main__":
    root = tk.Tk()
    app = MedicalApp(root)
    root.mainloop()
