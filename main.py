import os

LINE = "Every morning, Miso drags my left slipper \u2014 never the right one \u2014 to his food bowl and yells at it until breakfast appears."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
