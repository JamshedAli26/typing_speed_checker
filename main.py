import tkinter as tk
import time
import random

# List of sample words
words = [
    "python", "developer", "keyboard", "programming", "speed", "learning", "university",
    "machine", "language", "coding", "software", "project", "github", "analysis", "engineer"
]

# Initialize main window
root = tk.Tk()
root.title("Typing Speed Game")
root.geometry("650x500")
root.resizable(False, False)

# Variables
start_time = 0
word_to_type = ""
score = 0
attempts = 0
mistakes = []
time_limit = 30   # seconds

# Functions
def start_game():
    global start_time, score, attempts, mistakes
    score = 0
    attempts = 0
    mistakes = []
    start_time = time.time()
    entry.delete(0, tk.END)
    label_result.config(text="")
    mistakes_text.config(text="")
    next_word()
    update_timer()

def next_word():
    global word_to_type
    word_to_type = random.choice(words)
    label_word.config(text=word_to_type)
    entry.delete(0, tk.END)

def check_word(event=None):
    global score, attempts, mistakes
    typed = entry.get().strip()
    attempts += 1
    if typed == word_to_type:
        score += 1
    else:
        mistakes.append(f"❌ Typed: {typed} | ✅ Correct: {word_to_type}")
    next_word()

def update_timer():
    elapsed = int(time.time() - start_time)
    remaining = time_limit - elapsed
    label_timer.config(text=f"Time Left: {remaining}s")
    if remaining > 0:
        root.after(1000, update_timer)
    else:
        end_game()

def end_game():
    accuracy = (score / attempts * 100) if attempts > 0 else 0
    label_word.config(text="")
    entry.delete(0, tk.END)
    label_result.config(
        text=f"⏱️ Time’s up!\nScore: {score}/{attempts}\nAccuracy: {accuracy:.2f}%",
        fg="blue"
    )
    if mistakes:
        mistakes_text.config(text="Mistakes:\n" + "\n".join(mistakes), fg="red")
    else:
        mistakes_text.config(text="✅ No mistakes! Perfect run!", fg="green")

# UI Setup
label_title = tk.Label(root, text="⌨️ Typing Speed Game", font=("Arial", 20, "bold"))
label_title.pack(pady=10)

label_instructions = tk.Label(root, text="Type the words as fast as you can!", font=("Arial", 12))
label_instructions.pack()

label_word = tk.Label(root, text="", font=("Arial", 24, "bold"), fg="green")
label_word.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 16), justify="center")
entry.pack(pady=10)
entry.bind("<Return>", check_word)

label_timer = tk.Label(root, text=f"Time Left: {time_limit}s", font=("Arial", 14))
label_timer.pack()

label_result = tk.Label(root, text="", font=("Arial", 14))
label_result.pack(pady=20)

mistakes_text = tk.Label(root, text="", font=("Arial", 12), justify="left")
mistakes_text.pack(pady=10)

btn_start = tk.Button(root, text="Start Game", font=("Arial", 14), command=start_game)
btn_start.pack(pady=10)

root.mainloop()
