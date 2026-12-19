
import ipaddress
import subprocess
import xml.etree.ElementTree as ET


# Only scan our authorized Fedora lab machine
ALLOWED_TARGETS = {"192.168.36.129"}


def scan_target(target):

    # Validate target IP
    try:
        ip = ipaddress.ip_address(target)
    except ValueError:
        raise ValueError("Invalid IP address")

    if not ip.is_private or str(ip) not in ALLOWED_TARGETS:
        raise ValueError("Target is not in the authorized lab")
    # Execute Nmap safely
    command = [
        "nmap",
        "-sT",
        "-sV",
        "-T3",
        "-p", "8080",
        "-oX", "-",
        str(ip)
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=180,
            check=False
        )

    except subprocess.TimeoutExpired:
        raise RuntimeError("Scan timed out")

    except FileNotFoundError:
        raise RuntimeError("Nmap is not installed")

    if result.returncode != 0 and not result.stdout:
        raise RuntimeError(result.stderr or "Nmap scan failed")

    # Parse Nmap XML output
    try:
        root = ET.fromstring(result.stdout)
    except ET.ParseError:
        raise RuntimeError("Could not process Nmap results")

    host = root.find("host")

    if host is None:
        raise RuntimeError("No host information returned")

    status = host.find("status")
    host_status = status.get("state") if status is not None else "unknown"

    open_ports = []

    for port in host.findall(".//port"):

        state = port.find("state")

        if state is not None and state.get("state") == "open":

            service = port.find("service")

            open_ports.append({
                "port": port.get("portid"),
                "protocol": port.get("protocol"),
                "service": service.get("name", "unknown") if service is not None else "unknown",
                "product": service.get("product", "") if service is not None else "",
                "version": service.get("version", "") if service is not None else ""
            })

    return {
        "target": str(ip),
        "status": host_status,
        "open_ports": open_ports,
        "total_open_ports": len(open_ports)
    }

