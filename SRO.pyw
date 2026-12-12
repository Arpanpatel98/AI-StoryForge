import threading
import time
import ctypes
import tkinter as tk
from tkinter import ttk

user32 = ctypes.windll.user32
KEYEVENTF_KEYUP = 0x0002
VK_SHIFT = 0x10

running = False
worker = None
interval_seconds = 120

def press_shift():
    user32.keybd_event(VK_SHIFT, 0, 0, 0)
    time.sleep(0.05)
    user32.keybd_event(VK_SHIFT, 0, KEYEVENTF_KEYUP, 0)

def loop():
    global running
    while running:
        press_shift()
        status_var.set("Status: Running...")
        time.sleep(interval_seconds)

def start():
    global running, worker, interval_seconds
    if running:
        return
    try:
        interval_seconds = max(5, int(interval_var.get()))
    except ValueError:
        interval_seconds = 120
        interval_var.set("120")
    running = True
    worker = threading.Thread(target=loop, daemon=True)
    worker.start()
    status_var.set("Status: Running")

def stop():
    global running
    running = False
    status_var.set("Status: Stopped")

def on_close():
    stop()
    root.destroy()

root = tk.Tk()
root.title("SRO")
root.geometry("260x140")
root.resizable(False, False)

frame = ttk.Frame(root, padding=12)
frame.pack(fill="both", expand=True)

ttk.Label(frame, text="Interval (seconds):").pack(anchor="w")
interval_var = tk.StringVar(value="60")
ttk.Entry(frame, textvariable=interval_var, width=10).pack(anchor="w", pady=(0, 10))

status_var = tk.StringVar(value="Status: Stopped")
ttk.Label(frame, textvariable=status_var).pack(anchor="w", pady=(0, 10))

btns = ttk.Frame(frame)
btns.pack(fill="x")

ttk.Button(btns, text="Start", command=start).pack(side="left")
ttk.Button(btns, text="Stop", command=stop).pack(side="left", padx=8)
ttk.Button(btns, text="Exit", command=on_close).pack(side="right")

root.protocol("WM_DELETE_WINDOW", on_close)
root.mainloop()