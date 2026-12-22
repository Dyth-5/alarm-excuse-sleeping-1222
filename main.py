import os

TEXT = "I heard the alarm. I just assumed it was applauding my decision to stay asleep."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
