import tkinter as tk
import random
import winsound

root = tk.Tk()
root.title("OTP Verification System")
root.geometry("430x580")
root.resizable(False, False)
root.config(bg="#0f172a")

otp_value = ""
time_left = 0

# ---------- FUNCTIONS ----------

def play_sound():
    winsound.Beep(1200, 200)

def generate_otp():
    global otp_value, time_left
    mobile = mobile_entry.get()

    if len(mobile) != 10 or not mobile.isdigit():
        status_label.config(text="❌ Enter valid 10-digit mobile number", fg="red")
        return

    otp_value = str(random.randint(100000, 999999))
    otp_display.config(text=otp_value, fg="#22c55e")
    status_label.config(text=f"OTP sent to +91 {mobile}", fg="#38bdf8")
    time_left = 30
    otp_entry.delete(0, tk.END)
    play_sound()
    countdown()

def countdown():
    global time_left
    if time_left > 0:
        timer_label.config(text=f"⏳ OTP expires in {time_left}s")
        time_left -= 1
        root.after(1000, countdown)
    else:
        otp_display.config(text="------", fg="red")
        timer_label.config(text="❌ OTP Expired")
        status_label.config(text="Generate new OTP", fg="orange")

def verify_otp():
    user_otp = otp_entry.get()

    if time_left <= 0:
        status_label.config(text="❌ OTP expired", fg="red")
        return

    if user_otp == otp_value:
        status_label.config(text="✅ OTP Verified Successfully!", fg="#22c55e")
        play_sound()
    else:
        status_label.config(text="❌ Invalid OTP", fg="red")

# ---------- UI ----------

tk.Label(
    root,
    text="🔐 OTP Verification",
    font=("Segoe UI", 20, "bold"),
    bg="#0f172a",
    fg="#e0f2fe"
).pack(pady=20)

card = tk.Frame(root, bg="#1e293b")
card.pack(padx=20, pady=10, fill="both", expand=True)

# Mobile input
tk.Label(
    card,
    text="Mobile Number",
    font=("Segoe UI", 12),
    bg="#1e293b",
    fg="#94a3b8"
).pack(pady=10)

mobile_entry = tk.Entry(card, font=("Segoe UI", 14), justify="center")
mobile_entry.pack(pady=5)

# OTP display
tk.Label(
    card,
    text="Generated OTP",
    font=("Segoe UI", 12),
    bg="#1e293b",
    fg="#94a3b8"
).pack(pady=15)

otp_display = tk.Label(
    card,
    text="------",
    font=("Segoe UI", 28, "bold"),
    bg="#1e293b",
    fg="#22c55e"
)
otp_display.pack(pady=5)

# Timer
timer_label = tk.Label(
    card,
    text="",
    font=("Segoe UI", 12, "bold"),
    bg="#1e293b",
    fg="#facc15"
)
timer_label.pack(pady=10)

# OTP input
tk.Label(
    card,
    text="Enter OTP",
    font=("Segoe UI", 12),
    bg="#1e293b",
    fg="#94a3b8"
).pack(pady=10)

otp_entry = tk.Entry(card, font=("Segoe UI", 16), justify="center")
otp_entry.pack(pady=5)

# Status
status_label = tk.Label(
    card,
    text="Enter mobile number to receive OTP",
    font=("Segoe UI", 11),
    bg="#1e293b",
    fg="#38bdf8"
)
status_label.pack(pady=15)

# Buttons
tk.Button(
    card,
    text="Generate OTP",
    font=("Segoe UI", 14, "bold"),
    bg="#22c55e",
    width=18,
    pady=8,
    command=generate_otp
).pack(pady=8)

tk.Button(
    card,
    text="Verify OTP",
    font=("Segoe UI", 14, "bold"),
    bg="#4dabf7",
    width=18,
    pady=8,
    command=verify_otp
).pack(pady=8)

tk.Label(
    root,
    text="🔒 Secure one-time authentication system",
    font=("Segoe UI", 9),
    bg="#0f172a",
    fg="#64748b"
).pack(pady=10)

root.mainloop()