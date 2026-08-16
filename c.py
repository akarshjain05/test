import subprocess

def ping_server(ip_address: str):
    # DANGEROUS: Using shell=True with unfiltered user input
    # An attacker could pass: "127.0.0.1; rm -rf /"
    command = "ping -c 1 " + ip_address
    result = subprocess.run(command, shell=True, capture_output=True)
    
    return result.stdout
