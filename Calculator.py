import tkinter as tk
import json

with open('questions.json') as f:
    questions = json.load(f)

q_index = 0
score = 0

def load_question():
    selected.set(-1)
    q = questions[q_index]
    question_label.config(text=f"Q{q_index+1}: {q['question']}")
    for i, option_text in enumerate(q['options']):
        option_buttons[i].config(text=option_text)

def next_question():
    global q_index, score

    if selected.get() == questions[q_index]['answer']:
        score += 1
    q_index += 1

    if q_index < len(questions):
        load_question()
    else:
        show_result()

def show_result():

    for widget in root.winfo_children():
        widget.destroy()

    tk.Label(root, text="Quiz completed", font=("Arial", 20, "bold"), fg="#EA580C", bg="White").pack(pady=40)
    tk.Label(root, text=f"Your Score: {score}/{len(questions)}", font=("Arial", 24), bg="White").pack(pady=10)

root = tk.Tk()
root.title('Quiz Application')
root.geometry("600x400")
root.configure(bg='Orange')

selected = tk.IntVar()

tk.Label(root, text="Welcome to the quiz", font=("Arial", 24, "bold"), fg="#EA580C", bg="White").pack(pady=20)

question_label = tk.Label(root, text="", font=("Arial", 16), wraplength=500, justify="left", bg="White")
question_label.pack(pady=20)

option_buttons = []
for i in range(4):
    rb = tk.Radiobutton(
        root,
        text="",
        variable=selected,
        value=i,
        font=("Arial", 14),
        anchor="w",
        justify="left"
    )
    rb.pack(fill="x", padx=20, pady=5)
    option_buttons.append(rb)

# Show the Next Button
tk.Button(
    root,
    text="Next",
    command=next_question,
    font=("Arial", 14),
    bg="#4A90E2",
    fg="white",
    width=12
).pack(pady=20)

# Step 7
load_question()

root.mainloop()
        