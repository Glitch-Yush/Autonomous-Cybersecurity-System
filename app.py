
from flask import Flask, render_template, request
from scanners.nmap_scanner import scan_target
from scanners.whatweb_scanner import scan_whatweb
from database.db import initialize_db, save_scan, get_scans

app = Flask(__name__)

# Initialize SQLite database
initialize_db()


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    error = None
    whatweb_result = None

    if request.method == "POST":

        target = request.form.get("target", "").strip()

        try:
            # Run Nmap scan
            result = scan_target(target)

            # Save Nmap results in database
            save_scan(result)

            # Run WhatWeb separately
            try:
                whatweb_result = scan_whatweb(target)

            except Exception as e:
                whatweb_result = f"WhatWeb scan failed: {str(e)}"

        except Exception as e:
            error = str(e)

    # Retrieve scan history
    history = get_scans()

    return render_template(
        "index.html",
        result=result,
        error=error,
        whatweb_result=whatweb_result,
        history=history
    )


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
