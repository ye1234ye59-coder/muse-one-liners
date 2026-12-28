import os
os.makedirs('/output', exist_ok=True)
entry = "Marconi Union's \"Weightless\" — eight minutes engineered to lower your heart rate, looped for six hours because my anxiety had a deadline too."
open('/output/entry.txt', 'w', encoding='utf-8').write(entry + chr(10))
