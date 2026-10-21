from slime import Slime


SLIMES = [
    {"mark": "○", "footprint": "="},
    {"mark": "☆", "footprint": "~"},
]

slimes = [Slime(s["mark"], s["footprint"]) for s in SLIMES]

print("[List of runners]")
for i, s in enumerate(slimes, 1):
    print(f"No.{i}:{s.mark}")

print("[Bet]")
bet = int(input("No:"))



while not any(s.distance > 10 for s in slimes):
    print("-" * 20)
    for slime in slimes:
        slime.run()
print("-" * 20)

print("Winner!")
for s in slimes:
    if s.distance > 10:
        print(s.mark)

bet_slime = slimes[bet - 1]
print("You bet on " + bet_slime.mark)
if bet_slime.distance > 10:
    print("You win!")
else:
    print("You lose..")

