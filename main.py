import os

line = (
    "My umbrella flipped inside out in the rain, waved goodbye like a tiny parachute, "
    "and left me to arrive looking freshly baptised by the weather."
)
assert 1 <= len(line) <= 200 and "\n" not in line
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
