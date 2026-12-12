import tkinter as tk
from tkinter import messagebox
import os
import random

قائمة_الردود = [
    "إيه يا نجم؟ ركز شوية الله يكرمك!",
    "الإجابة دي انت مخترعها يعني؟",
    "غلط يا باشا.. شكلك كنت نايم في المحاضرة!",
    "يا خسارة تعليم زويل فيك يا شيخ!",
    "يا نهار اسوووود! مين قال لك الإجابة دي؟",
    "استحالة حاسبات زويل تخرج طالب يجاوب زي كده!",
    "الذكاء العام ليك فين يا معلم؟"
]

# --- 1.Ahmed
def load_data(filename):
    questions = []
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                if ',' in line:
                    questions.append(line.strip().split(','))
    return questions

def check_name(name):
    return name.strip() != ""

def clean_text(text):
    return text.strip().lower()

# --- 2.khairy
def get_grade_status(score, total):
    perc = (score / total) * 100 if total > 0 else 0
    if perc >= 90: return "ممتاز"
    elif perc >= 75: return "جيد جداً"
    elif perc >= 50: return "مقبول"
    else: return "راسب"

def save_to_file(name, score, total):
    grade = get_grade_status(score, total)
    with open("final_report.txt", "a", encoding='utf-8') as f:
        f.write(f"الطالب: {name} | الدرجة: {score}/{total} | التقدير: {grade}\n")

# --- 3.hamza
def compare_ans(u_ans, c_ans):
    return clean_text(u_ans) == clean_text(c_ans)

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("مسابقة زويل الممتعة - الفريق 5")
        self.root.geometry("550x550")
        self.root.configure(bg="#f0f0f0")
        self.score = 0
        self.current_q = 0
        self.user_name = ""
        self.qs = []
        self.setup_ui()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def setup_ui(self):
        self.clear()
        tk.Label(self.root, text="أهلاً بك يا نجم في المسابقة", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=30)
        tk.Label(self.root, text="اكتب اسمك هنا:", bg="#f0f0f0", font=("Arial", 11)).pack()
        self.name_ent = tk.Entry(self.root, font=("Arial", 12))
        self.name_ent.pack(pady=10)
        
        tk.Label(self.root, text="اختار المستوى اللي تقدر عليه:", bg="#f0f0f0", font=("Arial", 11)).pack(pady=10)
        tk.Button(self.root, text="سهل (Easy)", command=lambda: self.start("easy.txt"), bg="#2ecc71", fg="white", width=20).pack(pady=5)
        tk.Button(self.root, text="متوسط (Medium)", command=lambda: self.start("medium.txt"), bg="#f39c12", fg="white", width=20).pack(pady=5)
        tk.Button(self.root, text="صعب (Hard)", command=lambda: self.start("hard.txt"), bg="#e74c3c", fg="white", width=20).pack(pady=5)

    def start(self, filename):
        self.user_name = self.name_ent.get()
        if not check_name(self.user_name):
            messagebox.showwarning("تنبيه", "اكتب اسمك الأول يا بطل!")
            return
        
        self.qs = load_data(filename)
        if not self.qs:
            messagebox.showerror("خطأ", "الملف فاضي يا شيخ!")
            return
        
        random.shuffle(self.qs)
        self.current_q = 0
        self.score = 0
        self.show_q()

    def show_q(self):
        self.clear()
        if self.current_q < len(self.qs):
            q_data = self.qs[self.current_q]
            tk.Label(self.root, text=f"سؤال {self.current_q + 1} من {len(self.qs)}", font=("Arial", 12), bg="#f0f0f0").pack(pady=10)
            tk.Label(self.root, text=q_data[0], font=("Arial", 14, "bold"), wraplength=450, bg="#f0f0f0").pack(pady=30)
            
            tk.Label(self.root, text="اكتب إجابتك:", bg="#f0f0f0").pack(pady=5)
            self.ans_ent = tk.Entry(self.root, font=("Arial", 12))
            self.ans_ent.pack(pady=10)
            self.ans_ent.focus()
            
            tk.Button(self.root, text="تأكيد الإجابة", command=self.check, bg="#3498db", fg="white").pack(pady=20)
        else:
            self.finish()

    def check(self):
        u = self.ans_ent.get()
        c = self.qs[self.current_q][1]
        
        if compare_ans(u, c):
            self.score += 1
            messagebox.showinfo("صح", " ايوة يا هندسة فوق معانا كدة ! إجابة صح")
        else:
            roast = random.choice(قائمة_الردود)
            messagebox.showerror("غلط", f"{roast}\n\nالصح هو: {c}")
        
        self.current_q += 1
        self.show_q()

    def finish(self):
        self.clear()
        save_to_file(self.user_name, self.score, len(self.qs))
        
        grade = get_grade_status(self.score, len(self.qs))
        final_txt = f"خلصت يا {self.user_name}! 🎉\n\nدرجتك: {self.score} من {len(self.qs)}\nالتقدير: {grade}"
        
        tk.Label(self.root, text=final_txt, font=("Arial", 16, "bold"), bg="#f0f0f0").pack(pady=50)
        tk.Button(self.root, text="العب تاني", command=self.restart, width=15, bg="#3498db", fg="white").pack(pady=10)
        tk.Button(self.root, text="خروج", command=self.root.quit, width=15, bg="#e74c3c", fg="white").pack()

    def restart(self):
        self.setup_ui()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()