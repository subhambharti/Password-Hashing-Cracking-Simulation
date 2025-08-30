#!/usr/bin/env python3

import cgi
import hashlib

print("Content-type: text/html\n")  # CGI header

form = cgi.FieldStorage()

# Get file inputs
file1 = form[SHA-256.py]
file2 = form[Salted_SHA-256.py]

def read_hashes(file_item):
    """Read hashes from uploaded file"""
    hashes = set()
    if file_item.file:
        for line in file_item.file:
            hashes.add(line.strip().decode("utf-8"))
    return hashes

# Read hash values from both files
hashes1 = read_hashes(file1)
hashes2 = read_hashes(file2)

# Compare hashes
common_hashes = hashes1.intersection(hashes2)

# Display results
print("<h2>Comparison Results</h2>")
if common_hashes:
    print("<p><strong>✅ Matching Hashes Found:</strong></p>")
    print("<ul>")
    for h in common_hashes:
        print(f"<li>{h}</li>")
    print("</ul>")
else:
    print("<p><strong>❌ No Matching Hashes Found.</strong></p>")
