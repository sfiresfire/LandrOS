import tkinter as tk
from tkinter import ttk, messagebox
import platform
import shutil
import subprocess
import secrets
import string
import os
import sys
def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)
# ---------- Functions ----------

def show_system_info():
    output.delete("1.0", tk.END)

    info = f"""=== System Information ===

Operating System: {platform.system()}
Release: {platform.release()}
Version: {platform.version()}
Machine: {platform.machine()}
Processor: {platform.processor()}
Python Version: {platform.python_version()}
"""

    output.insert(tk.END, info)


def show_ip():
    output.delete("1.0", tk.END)

    try:
        result = subprocess.check_output(["ip", "addr"], text=True)
        output.insert(tk.END, result)
    except Exception as e:
        output.insert(tk.END, str(e))


def show_disk():
    output.delete("1.0", tk.END)

    total, used, free = shutil.disk_usage("/")

    info = f"""=== Disk Usage ===

Total: {total/(1024**3):.2f} GB
Used : {used/(1024**3):.2f} GB
Free : {free/(1024**3):.2f} GB
"""

    output.insert(tk.END, info)


def generate_password():
    output.delete("1.0", tk.END)

    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    password = "".join(secrets.choice(characters) for _ in range(16))

    output.insert(tk.END, "Generated Password:\n\n")
    output.insert(tk.END, password)


def ping_host():
    host = host_entry.get().strip()

    if host == "":
        messagebox.showwarning("Missing Host", "Enter an IP address or website.")
        return

    output.delete("1.0", tk.END)

    try:
        result = subprocess.check_output(
            ["ping", "-c", "4", host],
            text=True
        )

        output.insert(tk.END, result)

    except Exception as e:
        output.insert(tk.END, str(e))


# ---------- Window ----------

root = tk.Tk()

logo = tk.PhotoImage(file=resource_path("geeklandr.png"))

logo_label = tk.Label(root, image=logo)
logo_label.image = logo
logo_label.pack(pady=2)
root.title("Landr OS")
root.geometry("850x650")

title = tk.Label(
    root,
    text="GLandr OS -Version 1.5",
    font=("Arial", 22, "bold")
)
title.pack(pady=5)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

ttk.Button(button_frame, text="System Info", command=show_system_info).grid(row=0, column=0, padx=5, pady=5)

ttk.Button(button_frame, text="IP Address", command=show_ip).grid(row=0, column=1, padx=5, pady=5)

ttk.Button(button_frame, text="Disk Usage", command=show_disk).grid(row=0, column=2, padx=5, pady=5)

ttk.Button(button_frame, text="Generate Password", command=generate_password).grid(row=0, column=3, padx=5, pady=5)

host_frame = tk.Frame(root)
host_frame.pack(pady=10)

tk.Label(host_frame, text="Host:").pack(side=tk.LEFT)

host_entry = tk.Entry(host_frame, width=30)
host_entry.pack(side=tk.LEFT, padx=5)

ttk.Button(host_frame, text="Ping", command=ping_host).pack(side=tk.LEFT)

output = tk.Text(
    root,
    wrap="word",
    font=("Courier New", 10),
    width=100,
    height=55
)
output.pack(fill="both", expand=True, padx=10, pady=10)

ttk.Button(root, text="Exit", command=root.destroy).pack(pady=10)

root.mainloop() 
