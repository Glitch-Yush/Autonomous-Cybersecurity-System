
from scanners.whatweb_scanner import scan_whatweb

try:
    result = scan_whatweb("192.168.36.129")

    print("\n===== WHATWEB SCAN RESULTS =====")
    print(result)

except Exception as e:
    print("Error:", e)
