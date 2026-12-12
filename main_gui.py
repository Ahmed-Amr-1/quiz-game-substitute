import tkinter as tk
from tkinter import messagebox
import os
import random

# Ahmed -----------------------------------------------------------------------------------------
def load_data_from_file(filename):
    questions = []
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip() and ',' in line:
                    questions.append(line.strip().split(','))
    return questions

# khairy ---------------------------------------------------------------------------------------
def save_score_to_file(name, score, total):
    with open("final_report.txt", "a", encoding='utf-8') as f:
        f.write(f"Student: {name} | Score: {score}/{total}\n")

# hamza sami -------------------------------------------------------------------------------------
def check_answer_logic(user_ans, correct_ans):
    return user_ans.strip().lower() == correct_ans.strip().lower()

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("مسابقة جامعة زويل - الفريق 5")
        self.root.geometry("500x400")
        self.root.configure(bg="#f0f0f0")
        
        self.questions = load_data_from_file("questions.txt")
        if not self.questions:
            messagebox.showerror("خطأ", "ملف الأسئلة مش موجود أو فاضي!")
            self.root.quit()
        
        self.current_q = 0
        self.score = 0
        self.user_name = ""
        
        self.setup_welcome_screen()

    def setup_welcome_screen(self):
        self.clear_screen()
        
        lbl_welcome = tk.Label(self.root, text="مرحباً بك في Quiz Game", font=("Arial", 18, "bold"), bg="#f0f0f0")
        lbl_welcome.pack(pady=20)
        
        lbl_name = tk.Label(self.root, text="أدخل اسمك:", font=("Arial", 12), bg="#f0f0f0")
        lbl_name.pack(pady=5)
        
        self.name_entry = tk.Entry(self.root, font=("Arial", 12), width=25)
        self.name_entry.pack(pady=10)
        self.name_entry.focus()
        
        btn_start = tk.Button(self.root, text="ابدأ الآن", command=self.start_quiz, bg="#3498db", fg="white", font=("Arial", 12), width=20)
        btn_start.pack(pady=20)

    def start_quiz(self):
        self.user_name = self.name_entry.get()
        if not self.user_name or self.user_name.strip() == "":
            messagebox.showwarning("تنبيه", "ادخل اسمك الأول يا بطل!")
        else:
            self.show_question()

    def show_question(self):
        self.clear_screen()
        if self.current_q < len(self.questions):
            q_text = self.questions[self.current_q][0]
            
            lbl_progress = tk.Label(self.root, text=f"سؤال {self.current_q + 1} من {len(self.questions)}", font=("Arial", 10), bg="#f0f0f0", fg="#7f8c8d")
            lbl_progress.pack(pady=5)
            
            lbl_q = tk.Label(self.root, text=q_text, font=("Arial", 14, "bold"), bg="#f0f0f0", wraplength=450)
            lbl_q.pack(pady=20)
            
            lbl_ans = tk.Label(self.root, text="إجابتك:", font=("Arial", 11), bg="#f0f0f0")
            lbl_ans.pack(pady=5)
            
            self.ans_entry = tk.Entry(self.root, font=("Arial", 12), width=25)
            self.ans_entry.pack(pady=10)
            self.ans_entry.focus()
            
            btn_next = tk.Button(self.root, text="التالي", command=self.process_answer, bg="#2ecc71", fg="white", font=("Arial", 12), width=20)
            btn_next.pack(pady=10)
            
            self.root.bind('<Return>', lambda e: self.process_answer())
        else:
            self.show_final_results()

    def process_answer(self):
        user_ans = self.ans_entry.get()
        if not user_ans.strip():
            messagebox.showwarning("تنبيه", "اكتب إجابة يا معلم!")
            return
        
        correct_ans = self.questions[self.current_q][1]
        
        if check_answer_logic(user_ans, correct_ans):
            self.score += 1
            messagebox.showinfo("صح", "إجابة ممتازة! عاش يا هندسة")
        else:
            messagebox.showerror("خطأ", f"للاسف غلط فوق معانا كدة\n\nالصح هو: {correct_ans}")
        
        self.current_q += 1
        self.show_question()

    def show_final_results(self):
        self.clear_screen()
        
        final_msg = f"خلصنا يا {self.user_name}! \n\nدرجتك: {self.score} من {len(self.questions)}"
        
        lbl_result = tk.Label(self.root, text=final_msg, font=("Arial", 16, "bold"), bg="#f0f0f0")
        lbl_result.pack(pady=30)
        
        save_score_to_file(self.user_name, self.score, len(self.questions))
        
        btn_exit = tk.Button(self.root, text="خروج", command=self.root.quit, bg="#e74c3c", fg="white", font=("Arial", 12), width=20)
        btn_exit.pack(pady=10)

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()