
import ipaddress
import subprocess

ALLOWED_TARGETS = {"192.168.36.129"}


def scan_nikto(target):

    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        raise ValueError("Invalid IP address")

    if str(ip) not in ALLOWED_TARGETS:
        raise ValueError("Unauthorized target")

    url = f"http://{ip}:8080"

    command = [
        "nikto",
        "-host", url,
        "-nointeractive"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=360
        )

    except subprocess.TimeoutExpired:
        raise RuntimeError("Nikto scan timed out")

    if result.returncode != 0 and not result.stdout:
        raise RuntimeError(result.stderr or "Nikto scan failed")

    return result.stdout.strip()

