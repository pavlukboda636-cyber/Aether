import subprocess
DRY_RUN = True
def block_ip(ip):
    rule_name = f"Aether-1Block_{ip}"
    cmd = ["netsh", "advfirewall", "firewall", "add", "rule", f"name={rule_name}", "dir=in", "action=block", f"remoteip={ip}"]
    if DRY_RUN:
        print(f"DRY RUN: Would execute command: {' '.join(cmd)}")
        return True
    else:
        try:
            subprocess.run(cmd, check=True)
            print(f"Successfully blocked IP: {ip}")
            return True
        except Exception as e:
            print(f"Failed to block IP {ip}. Error: {e}")
            return False
def unblock_ip(ip):
    rule_name = f"Aether-1Block_{ip}"
    cmd = ["netsh", "advfirewall", "firewall", "delete", "rule", f"name={rule_name}"]
    if DRY_RUN:
        print(f"DRY RUN: Would remove rule: {' '.join(cmd)}")
        return True
    else:
        try:
            subprocess.run(cmd, check=True)
            print(f"Successfully removed rule for IP: {ip}")
            return True
        except Exception as e:
            print(f"Failed to remove rule for IP {ip}. Error: {e}")
            return False