
from scanners.nikto_scanner import scan_nikto

try:
    result = scan_nikto("192.168.36.129")

    print("\n===== NIKTO SCAN RESULTS =====")
    print(result)

except Exception as e:
    print("Error:", e)

