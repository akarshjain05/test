import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route("/ping")
def ping():
    # VULNERABLE: Takes user input directly from the URL and executes it in a shell command.
    # An attacker could pass `?ip=8.8.8.8; cat /etc/passwd` to execute arbitrary commands!
    target_ip = request.args.get("ip", "8.8.8.8")
    
    # Do not use shell=True with untrusted input!
    result = subprocess.check_output(f"ping -c 1 {target_ip}", shell=True)
    
    return f"<pre>{result.decode('utf-8')}</pre>"
