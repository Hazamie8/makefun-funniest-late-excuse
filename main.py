import os

LINE = "Sorry I'm late: my GPS said 'recalculating' so many times I assumed we were both lost and stopped for coffee to discuss it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(LINE + "\n")
print(LINE)
