print("Aether-1 Mini")
print("Initializing security modules...")
print("System status: ONLINE")
status = input("Server status: ").lower()
if status == "online":
    print("Server is operating normally.")
elif status == "maintenance":
    print("Server is under maintenance")
else:
    print("Server status requires inspection")
for check in range(1, 4):
    print(f"Security check {check}...")
print("Monitoring cycle complete.")

level = input("Event level: ").lower()
def  analyze_event(level):
    if level == "high":
        return "WARNING"
    elif level == "low":
        return "NORMAL"
    elif level == "medium": 
        return "CAUTION"
    else:
        return "UNKNOWN"    
result = analyze_event(level)
print(result)

level1 = input("Event level 1: ").lower()
result1 = analyze_event(level1)
print(result1)
level2 = input("Event level 2: ").lower()
result2 = analyze_event(level2)
print(result2)
level3 = input("Event level 3: ").lower()
result3 = analyze_event(level3)
print(result3)

def generate_summary(result1, result2, result3):
    return f"[AETHER-1] Event summary\nThreat levels:\n1. {result1}\n2. {result2}\n3. {result3}"
    
final_report = generate_summary(result1, result2, result3)
print(final_report)

def determine_action(result1, result2, result3):
    if result1 == "WARNING" or result2 == "WARNING" or result3 == "WARNING":
        return "Immediate action required!"
    elif result1 == "CAUTION" or result2 == "CAUTION" or result3 == "CAUTION":
        return "Monitor closely."
    elif result1 == "NORMAL" and result2 == "NORMAL" and result3 == "NORMAL":
        return "No action needed."
    else:
        return "Unknown threat level."
action = determine_action(result1, result2, result3)
print(action)