
import tkinter as tk
from tkinter import ttk
import pandas as pd

root=tk.Tk()
root.title("Attendance Records")
root.geometry("900x500")

tree=ttk.Treeview(root,columns=("Name","Date","Time"),show="headings")
for c in ("Name","Date","Time"):
    tree.heading(c,text=c)
    tree.column(c,width=250)

tree.pack(fill="both",expand=True)

try:
    df=pd.read_csv("attendance.csv")
    df=df.drop_duplicates()
    for _,row in df.iterrows():
        tree.insert("", "end", values=(row["Name"],row["Date"],row["Time"]))
except Exception:
    pass

root.mainloop()
