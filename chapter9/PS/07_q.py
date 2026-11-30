
from pathlib import Path

file_path = Path(__file__).parent / "log.txt"

with open(file_path) as f:
    lines = f.readlines()

lineno = 1

for line in lines:
    if "python" in line.lower():
        print(f"Yes, Python is present. Line no: {lineno}")
        break
    lineno += 1
else:
    print("No Python is not present")
