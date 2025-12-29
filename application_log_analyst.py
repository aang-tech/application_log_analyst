import os
import re

print("hello world")
theFile = open("app.txt", "r")
lines = theFile.readlines()
print(len(lines))
for line in lines:
    if re.search(r'ERROR', line) or re.search(r'CRITICAL', line):
        print(line.strip())
    print("--")

theFile.close()