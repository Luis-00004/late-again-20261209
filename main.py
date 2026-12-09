# Setup: the cat creates the obstacle.
SETUP = "My cat sat on my keys,"
# Claim: the cat escalates with legal language.
CLAIM = "claimed squatter's rights over the front door,"
# Punchline: the human loses the negotiation.
PUNCHLINE = "and I lost the negotiation."

LINE = " ".join([SETUP, CLAIM, PUNCHLINE])

if not 1 <= len(LINE) <= 139:
    raise ValueError("excuse must be 1-139 characters")

with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(LINE + "\n")
