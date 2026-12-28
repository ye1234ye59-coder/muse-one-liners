import os
os.makedirs('/output', exist_ok=True)
entry = "Sorry I'm late — Monday ate my alarm, and I had to negotiate its release one snooze at a time."
open('/output/entry.txt', 'w', encoding='utf-8').write(entry + chr(10))
