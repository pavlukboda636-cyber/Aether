from ai_analyst import analyze_threat
import time
import defender
import firewall_controller
fake_threat = {"name": "win_update_v2.exe", "pid": 9999, "exe": "C:\\Users\\User\\AppData\\Local\\Temp\\win_update_v2.exe", "parent_name": "WINWORD.EXE"}
fake_safe = {"name": "chrome.exe", "pid": 1234, "exe": "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe", "parent_name": "explorer.exe"}
analysis_result_threat = analyze_threat(fake_threat)
time.sleep(5)
analysis_result_safe = analyze_threat(fake_safe)
print("Analysis Result for Fake Threat:")
print(analysis_result_threat)
print("Analysis Result for Fake Safe:")
print(analysis_result_safe)
defender.log_event(f"[TEST] Analysis Result for Fake Threat: {analysis_result_threat}")
defender.log_event(f"[TEST] Analysis Result for Fake Safe: {analysis_result_safe}")
if "[BLOCK]" in analysis_result_threat:
    firewall_controller.block_ip("198.51.100.42")  # Example IP for testing 