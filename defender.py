import os
import random
import time
import firewall_controller
import sys
BASE_DIR = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))
LOG_PATH = os.path.join(BASE_DIR, "aether.log")
trusted_ips = ("192.168.1.1", "10.0.0.1")
def cloudflare_challenge(ip):
    print(f"Cloudflare challenge detected for IP: {ip}. Please complete the CAPTCHA to continue.")
    passed = firewall_controller.block_ip(ip)
    if passed:
        print("CAPTCHA completed successfully.")
        return True
    else:
        print("CAPTCHA failed. Please try again.")
        return False
    time.sleep(2)

def log_event(message):
    with open(LOG_PATH, "a", encoding="utf-8") as file:
        file.write(message + "\n")
def ban_ip(ip):
    firewall_controller.block_ip(ip)
    log_event(f"[BLOCKED] IP: {ip} | Reason: Suspicious activity detected")
