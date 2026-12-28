import os
os.makedirs('/output', exist_ok=True)
entry = "In my defense, I was hired for drizzle, not for auditioning as a parachute in a hurricane."
open('/output/entry.txt', 'w', encoding='utf-8').write(entry + chr(10))
