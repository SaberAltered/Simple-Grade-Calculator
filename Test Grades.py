import tkinter as tk
from tkinter import messagebox


def calculate_grade(score, total):
    percent = (score / total) * 100
    if percent >= 93:
        return "A"
    elif percent >= 90:
        return "A-"
    elif percent >= 87:
        return "B+"
    elif percent >= 83:
        return "B"
    elif percent >= 80:
        return "B-"
    elif percent >= 70:
        return "C"
    elif percent >= 60:
        return "D"
    else:
        return "F"


def on_calculate():
    try:
        score = float(entry_score.get())
        total = float(entry_total.get())
        
  
        grade = calculate_grade(score, total)
        percent = (score / total) * 100
        
       
        messagebox.showinfo("Results", f"You scored: {percent:.2f}%\nYour grade is: {grade}")
    
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values for score and total.")


window = tk.Tk()
window.title("Grade Calculator")


window.geometry("300x200")  # Change the size here


label_score = tk.Label(window, text="Enter your score:")
label_score.pack()

entry_score = tk.Entry(window)
entry_score.pack()

label_total = tk.Label(window, text="Enter total possible points:")
label_total.pack()

entry_total = tk.Entry(window)
entry_total.pack()

button_calculate = tk.Button(window, text="Calculate Grade!", command=on_calculate)
button_calculate.pack()

# Start the GUI loop
window.mainloop()
