import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import tkinter as tk
from tkinter import messagebox

# global data
df = None

# function to generate data
def generate_data():
    global df
    normal_data = np.random.normal(50, 5, 1000)
    anomalies = np.array([100, 110, 120])
    data = np.concatenate([normal_data, anomalies])
    df = pd.DataFrame(data, columns=["Traffic"])
    messagebox.showinfo("Success", "Data Generated!")

# function to detect anomalies
def detect_anomalies():
    global df
    if df is None:
        messagebox.showerror("Error", "Generate data first!")
        return

    model = IsolationForest(contamination=0.01)
    df["Anomaly"] = model.fit_predict(df)

    # plot
    plt.scatter(range(len(df)), df["Traffic"], c=df["Anomaly"])
    plt.title("Anomaly Detection")
    plt.xlabel("Index")
    plt.ylabel("Traffic")
    plt.show()

# GUI setup
root = tk.Tk()
root.title("Cybersecurity Anomaly Detection")

root.geometry("400x200")

# buttons
btn1 = tk.Button(root, text="Generate Data", command=generate_data)
btn1.pack(pady=10)

btn2 = tk.Button(root, text="Detect Anomalies", command=detect_anomalies)
btn2.pack(pady=10)

# run app
root.mainloop()