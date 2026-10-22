import re
import time
from slime import Slime


SLIMES = [
    {"mark": "○", "footprint": "="},
    {"mark": "☆", "footprint": "~"},
]

slimes = [Slime(s["mark"], s["footprint"]) for s in SLIMES]

print("[List of runners]")
for i, s in enumerate(slimes, 1):
    print(f"No.{i}:{s.mark}")

# 正規化
while True:
    print("[Bet]")
    bet = input("No:")
    if re.match(r"^[0-9０-９]+$", bet) and 1 <= int(bet) <= len(slimes):
        bet = int(bet)
        break

# sleep
print("[On your mark]")
i = 3
while i > 0:
    print(i, end=" ", flush=True)
    time.sleep(1)
    i -= 1
print("Go!!")


while not any(s.distance > 10 for s in slimes):
    print("-" * 20)
    for slime in slimes:
        slime.run()
print("-" * 20)


print("Winner!")
for s in slimes:
    if s.distance > 10:
        print(s.mark)

# 賭け
bet_slime = slimes[bet - 1]
print("You bet on " + bet_slime.mark)
if bet_slime.distance > 10:
    print("You win!")
else:
    print("You lose..")

