import psutil
import defender
from ai_analyst import analyze_threat
import firewall_controller
active_ips = []
WHITELIST_PROCESSES = ["svchost.exe", "explorer.exe", "chrome.exe", "firefox.exe", "python.exe", "pythonw.exe", "cmd.exe", "powershell.exe"]
def scan_connections():
    defender.log_event("[SCAN] Initiating network scan for active connections...")
    connections = psutil.net_connections(kind='inet')
    checked_pids = set()
    for conn in connections:
        if conn.raddr:
            remote_ip = conn.raddr.ip
            remote_port = conn.raddr.port
            #print(f"Active connection -> IP: {remote_ip}, Port: {remote_port}")
        
            pid = conn.pid
            if remote_ip in ("127.0.0.1", "::1") or pid == 0:
                continue
            try:
                process = psutil.Process(pid)  
                proc_name = process.name()
                proc_path = process.exe() 
                parent_name = "N/A"
                try:
                    parent = process.parent()
                    if parent:
                        parent_name = parent.name()
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
                if proc_name.lower() == "svchost.exe" and proc_path.lower() not in ("c:\\windows\\system32\\svchost.exe", "c:/windows/system32/svchost.exe"):
                    defender.log_event(f"[ALERT] Suspicious svchost.exe detected at {proc_path}. Potential malware activity.")
                    print(f"Suspicious process detected: {proc_name} at {proc_path}. Potential malware activity.")   
                elif proc_name.lower() == "explorer.exe" and proc_path.lower() not in ("c:\\windows\\explorer.exe", "c:/windows/explorer.exe"):
                    if pid not in checked_pids:
                        verdict = analyze_threat({"name": proc_name, "pid": pid, "exe": proc_path, "parent_name": parent_name})
                        defender.log_event(f"[AI] Verdict for {proc_name} (PID: {pid}): {verdict}")
                        if "[BLOCK]" in verdict:
                            defender.log_event(f"[ACTION] Blocking IP {remote_ip} due to suspicious process {proc_name}.")
                            firewall_controller.block_ip(remote_ip)
                        checked_pids.add(pid)
                elif "\\temp\\" in proc_path.lower() or "\\appdata\\local\\temp\\" in proc_path.lower():
                    
                    if pid not in checked_pids:                       
                        verdict = analyze_threat({"name": proc_name, "pid": pid, "exe": proc_path, "parent_name": parent_name})
                        defender.log_event(f"[AI] Verdict for {proc_name} (PID: {pid}): {verdict}")
                        if "[BLOCK]" in verdict:
                            defender.log_event(f"[ACTION] Blocking IP {remote_ip} due to suspicious process {proc_name}.")
                            firewall_controller.block_ip(remote_ip)
                        checked_pids.add(pid)
            except Exception as e:
                proc_name = f"Error: {e}"
                proc_path = "N/A"
            defender.log_event(f"[SCAN] Process ID: {pid}, Process Name: {proc_name}, Port: {remote_port}")
            if proc_name.lower() not in [p.lower() for p in WHITELIST_PROCESSES] and remote_ip not in defender.trusted_ips:
                analyze_threat({"name": proc_name, "pid": pid, "exe": proc_path, "parent_name": parent_name})
                defender.log_event(f"[SCAN] Process ID: {pid}, Process Name: {proc_name}, Port: {remote_port}") 
            active_ips.append(remote_ip)
    return active_ips

#scan_connections()