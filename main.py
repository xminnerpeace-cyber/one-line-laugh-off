# The One-Line Laugh-Off — one funny line, short enough to read in one breath
line = "I told my wallet a joke, it laughed so hard it opened itself and my money fell out."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
# End of entry — single line, 1 to 200 chars in /output/entry.txt
