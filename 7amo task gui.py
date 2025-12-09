import tkinter as tk
from tkinter import messagebox

win = tk.Tk()
win.title("Restaurant")
win.geometry("240x250")

tk.Label(win, text="Food").grid(row=0, column=0)
food = tk.Listbox(win, height=4)
for i in ["Burger", "Pizza", "Salad", "Fries"]:
    food.insert(tk.END, i)
food.grid(row=1, column=0, padx=10)

tk.Label(win, text="Drinks").grid(row=0, column=1)
drinks = tk.Listbox(win, height=4)
for i in ["Water", "Juice", "Soda", "Coffee"]:
    drinks.insert(tk.END, i)
drinks.grid(row=1, column=1, padx=10)

def bill():
    prices = {
        "Burger":20, "Pizza":30, "Salad":10, "Fries":15,
        "Water":0, "Juice":10, "Soda":5, "Coffee":5
    }
    total = 0
    if food.curselection():
        total += prices[food.get(food.curselection())]
    if drinks.curselection():
        total += prices[drinks.get(drinks.curselection())]

    if total == 0:
        messagebox.showerror("Error", "Select something")
    else:
        messagebox.showinfo("Bill", f"Total: {total} EGP")

def add():
    order = ""
    if food.curselection():
        order += food.get(food.curselection()) + "\n"
    if drinks.curselection():
        order += drinks.get(drinks.curselection()) + "\n"
    if order:
        messagebox.showinfo("Order", "Added:\n" + order)
    else:
        messagebox.showerror("Error", "Select something")

tk.Button(win, text="Add Order", width=12, command=add).grid(row=2, column=0, pady=10)
tk.Button(win, text="Bill", width=12, command=bill).grid(row=2, column=1)
tk.Button(win, text="Exit", width=25, command=win.destroy).grid(row=3, column=0, columnspan=2, pady=10)

win.mainloop()