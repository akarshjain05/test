import requests
from flask import request, Flask

app = Flask(__name__)

@app.route("/proxy")
def fetch_external_url():
    # DANGEROUS: Directly passes a web request argument into a network call (SSRF)
    # An attacker could pass "?url=http://169.254.169.254" to steal cloud secrets!
    response = requests.get(request.args.get("url"))
    return response.text
