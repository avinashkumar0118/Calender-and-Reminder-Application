import tkinter as tk
from tkinter import messagebox, simpledialog
from tkcalendar import Calendar
import json
import os

reminders = {}

def load_reminders():
    global reminders
    if os.path.exists("reminders.json"):
        with open("reminders.json", "r") as f:
            reminders = json.load(f)

def save_reminders():
    with open("reminders.json", "w") as f:
        json.dump(reminders, f, indent=4)

def add_reminder():
    date = cal.get_date()
    reminder = simpledialog.askstring("Add Reminder", f"Enter reminder for {date}:")
    if reminder:
        if date not in reminders:
            reminders[date] = []
        reminders[date].append(reminder)
        save_reminders()

def view_reminders():
    date = cal.get_date()
    if date in reminders:
        reminder_text = "\n".join(reminders[date])
        messagebox.showinfo(f"Reminders for {date}", reminder_text)
    else:
        messagebox.showinfo("No Reminders", f"No reminders for {date}.")

def delete_reminder():
    date = cal.get_date()
    if date in reminders:
        reminder_text = "\n".join(
            f"{i + 1}. {r}" for i, r in enumerate(reminders[date])
        )
        choice = simpledialog.askinteger("Delete Reminder", f"Choose one to delete:\n{reminder_text}")
        if choice and 1 <= choice <= len(reminders[date]):
            reminders[date].pop(choice - 1)
            if not reminders[date]:
                del reminders[date]
            save_reminders()
    else:
        messagebox.showinfo("No Reminders", f"No reminders to delete for {date}.")

# GUI
root = tk.Tk()
root.title("Monthly Calendar with Reminders")

cal = Calendar(root, selectmode='day')
cal.pack(pady=20)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Reminder", command=add_reminder).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="View Reminder", command=view_reminders).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Delete Reminder", command=delete_reminder).grid(row=0, column=2, padx=5)

load_reminders()
root.mainloop()
