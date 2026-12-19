from scanners.nmap_scanner import scan_target

try:
    result = scan_target("192.168.36.129")

    print("\n===== NMAP SCAN RESULTS =====")
    print("Target:", result["target"])
    print("Status:", result["status"])
    print("Open Ports:", result["total_open_ports"])

    for port in result["open_ports"]:
        print(port)

except Exception as e:
    print("Error:", e)
