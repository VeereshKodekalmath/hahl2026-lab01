import sys
import urllib.request

try:
    r = urllib.request.urlopen("http://localhost:5000/health", timeout=2)
    sys.exit(0 if r.status == 200 else 1)
except Exception:
    sys.exit(1)