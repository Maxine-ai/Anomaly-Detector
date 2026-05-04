import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import tkinter as tk
from tkinter import ttk, messagebox

df = None

# -------- FUNCTIONS -------- #

def generate_data():
    global df
    try:
        size = int(entry_size.get())
    except:
        messagebox.showerror("Error", "Enter valid number")
        return

    normal_data = np.random.normal(50, 5, size)
    anomalies = np.array([100, 110, 120])
    data = np.concatenate([normal_data, anomalies])

    df = pd.DataFrame(data, columns=["Traffic"])

    show_table(df.head(20))
    messagebox.showinfo("Success", "Data Generated!")

def detect_anomalies():
    global df
    if df is None:
        messagebox.showerror("Error", "Generate data first!")
        return

    model = IsolationForest(contamination=0.02)
    df["Anomaly"] = model.fit_predict(df)

    show_table(df.head(20))

    plt.scatter(range(len(df)), df["Traffic"], c=df["Anomaly"])
    plt.title("Anomaly Detection (Cybersecurity)")
    plt.xlabel("Index")
    plt.ylabel("Traffic")
    plt.show()

def show_table(data):
    for row in tree.get_children():
        tree.delete(row)

    for index, row in data.iterrows():
        tree.insert("", "end", values=(index, row["Traffic"], row.get("Anomaly", "")))

# -------- UI -------- #

root = tk.Tk()
root.title("Cybersecurity Anomaly Detection System")
root.geometry("700x500")

# Title
title = tk.Label(root, text="Anomaly Detection Dashboard", font=("Arial", 16, "bold"))
title.pack(pady=10)

# Input frame
frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Data Size:").grid(row=0, column=0, padx=5)
entry_size = tk.Entry(frame)
entry_size.insert(0, "1000")
entry_size.grid(row=0, column=1, padx=5)

# Buttons
btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

btn1 = tk.Button(btn_frame, text="Generate Data", bg="lightblue", command=generate_data)
btn1.grid(row=0, column=0, padx=10)

btn2 = tk.Button(btn_frame, text="Detect Anomalies", bg="lightgreen", command=detect_anomalies)
btn2.grid(row=0, column=1, padx=10)

# Table
columns = ("Index", "Traffic", "Anomaly")
tree = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(expand=True, fill="both", pady=10)

# Run app
root.mainloop()