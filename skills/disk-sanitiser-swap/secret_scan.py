#!/usr/bin/env python3
"""secret_scan.py FILE... : exit 1 if a file looks like it contains a key/token/passphrase/private key. Prints line numbers only, never the match."""
import re, sys
P = re.compile(r"(\bsk-[A-Za-z0-9_\-]{12,}|ghp_[A-Za-z0-9]{20,}|xox[abp]-[A-Za-z0-9\-]{10,}|AIza[0-9A-Za-z_\-]{20,}|Bearer\s+[A-Za-z0-9._\-]{16,}|[A-Fa-f0-9]{40,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|(?i:(passphrase|password|secret|api[_-]?key|token)\s*[:=]\s*[\"']?[A-Za-z0-9/+_\-]{12,}))")
bad = 0
for f in sys.argv[1:]:
    for n, l in enumerate(open(f, errors="replace"), 1):
        if P.search(l):
            print(f"{f}:{n}: looks secret"); bad = 1
print("CLEAN" if not bad else "FOUND POSSIBLE SECRETS (fix before pasting)")
sys.exit(bad)
