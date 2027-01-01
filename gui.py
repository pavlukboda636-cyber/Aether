import tkinter as tk
import os
import defender
import network_scanner
import firewall_controller
import sys
import threading
BASE_DIR = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "aether.log")
root = tk.Tk()
root.title("Aether-1 Security Agent")
root.geometry("750x500")
root.configure(bg="#121212")
tk.Label(fg="#00FFAA",bg="#121212",font=("Consolas", 16, "bold"), text="AETHER-1 // SYSTEM SHIELD").pack(pady=10)
log_box = tk.Text(bg="#1E1E1E", fg="#FFFFFF", font=("Consolas", 10))
log_box.pack(fill="both", expand=True, padx=15, pady=10)
def run_scan_threaded():
    threading.Thread(target=start_scan, daemon=True).start()
def start_scan():
    defender.log_event("[SCAN] User initiated network scan...")
    threading.Thread(target=network_scanner.scan_connections, daemon=True).start()
scan_btn = tk.Button(root, text="Run Scan", command=start_scan, bg="#00FFAA", fg="#121212", font=("Consolas", 11, "bold"))
scan_btn.pack(pady=10)

def update_logs():
    try:
        with open(LOG_PATH, "r", encoding="utf-8", errors="replace") as file:
            logs_text = file.read()
    except FileNotFoundError:
        logs_text = "log file is still empty..."
    except Exception as e:
        logs_text = f"Error reading log file: {e}"
        
    log_box.config(state="normal")
    log_box.delete("1.0", tk.END)
    log_box.insert(tk.END, logs_text)
    log_box.config(state="disabled")
    log_box.see(tk.END)
    root.after(1000, update_logs)
def toggle_mode():
    firewall_controller.DRY_RUN = not firewall_controller.DRY_RUN
    toggle_btn.config(text="DRY RUN: ON" if firewall_controller.DRY_RUN else "DRY RUN: OFF")
toggle_btn = tk.Button(root, text="DRY RUN: ON", command=toggle_mode, bg="#FFAA00", fg="#121212", font=("Consolas", 11, "bold"))
toggle_btn.pack(pady=5)
ip_entry = tk.Entry(root, bg="#1E1E1E", fg="#FFFFFF", font=("Consolas", 11))
def manual_unblock():
    target_ip = ip_entry.get().strip()
    if target_ip:
        firewall_controller.unblock_ip(target_ip)
        
ip_entry.delete(0, tk.END)
ip_entry.pack(pady=5)
unblock_btn = tk.Button(root, text="Unblock IP", command=manual_unblock, bg="#FF5555", fg="#121212", font=("Consolas", 10, "bold"))
unblock_btn.pack(pady=5)
print(f"[INFO] GUI initialized. Reading from: {LOG_PATH}.")
update_logs()
root.mainloop()