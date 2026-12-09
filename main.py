LINE = "My cat sat on my keys, claimed squatter's rights over the front door, and I lost the negotiation."

with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(LINE + "\n")
