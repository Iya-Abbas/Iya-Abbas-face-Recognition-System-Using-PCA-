
import tkinter as tk
from tkinter import messagebox
import subprocess

def register_face():
    subprocess.Popen(["py","register_face.py"])

def train_model():
    subprocess.Popen(["py","train_model.py"])

def recognize_face():
    subprocess.Popen(["py","recognize_face.py"])

def view_attendance():
    subprocess.Popen(["py","attendance_viewer.py"])

def about():
    messagebox.showinfo(
        "About Project",
        "Face Recognition System Using PCA\n\nDeveloped by Iya-Abbas\n\nFeatures:\n• Face Registration\n• PCA Training\n• Face Recognition\n• Attendance Management"
    )

root=tk.Tk()
root.title("Face Recognition System Using PCA - Developed by Iya-Abbas")
root.geometry("900x650")
root.configure(bg="#f4f6f8")

tk.Label(root,text="FACE RECOGNITION SYSTEM USING PCA",
         font=("Arial",22,"bold"),
         bg="#f4f6f8",fg="#1f3b73").pack(pady=20)

tk.Label(root,text="Developed by Iya-Abbas",
         font=("Arial",12),
         bg="#f4f6f8").pack(pady=5)

for t,c in [
("Register Face",register_face),
("Train Model",train_model),
("Recognize Face",recognize_face),
("View Attendance",view_attendance),
("About Project",about)
]:
    tk.Button(root,text=t,width=25,height=2,command=c).pack(pady=10)

tk.Button(root,text="Exit",width=25,height=2,command=root.destroy).pack(pady=10)
root.mainloop()
