from slime import Slime


# SLIMES = [
#     {"mark":"⭕️", "footprint":"-"},
#     {"mark":"🌟", "footprint":"~"}
# ]

slimes = [Slime("○", "="), Slime("☆", "~")]

while not any(s.distance > 10 for s in slimes):
    print("-" * 20)
    for slime in slimes:
        slime.run()
print("-" * 20)


