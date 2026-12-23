import os

msg = (
    "I warned you at 20%, begged at 10%, "
    "now at 1% I'm writing my will: "
    "the charger gets nothing. "
    "He never even showed up."
)

assert 1 <= len(msg) <= 140
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(msg + "\n")
