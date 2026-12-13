"""Game-character Yelp-review entry, filed from inside the save file.

Craft notes: the brief wants star-rating energy, one concrete player
habit, and a joke in the character's voice. I stacked three habits the
brief itself names \u2014 respawning into the same death, hoarding loot,
going AFK \u2014 but gave each a specific, slightly wounded detail: the
lava pit has a count (14), the loot is a sandwich taken off my own
corpse, and the AFK hour is spent facing a wall. Escalation matters:
deaths are funny, corpse-looting is personal, and the wall is the
quiet final insult. One star, because the character has to keep
living with this player. Deterministic, under 199 characters.
"""
import os

# Revision pass: "respawned me" instead of "respawned" puts the pain on
# the reviewer, and the sandwich stays because no legendary sword would
# be as insulting.
# Finisher check: the numbers escalate the grievance — 14 deaths, one
# sandwich, a full hour — so the wall reads as neglect, not a pause.
ENTRY = (
    "\u2605\u2606\u2606\u2606\u2606 He respawned me into the same lava pit 14 times, looted "
    "my corpse for a sandwich, then left me AFK facing a wall for an hour."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
