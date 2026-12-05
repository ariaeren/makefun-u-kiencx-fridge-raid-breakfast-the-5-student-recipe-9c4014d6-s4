import os

# Fridge Raid Breakfast: the judged artifact is one full recipe (gate: UTF-8, 1-1000 chars)
# written to /output/entry.txt. The recipe text lives in ENTRY (kit judge-gate readable form).
ENTRY = (
"Tuna Power Melt\n"
"Ingredients: 1 can tuna (~120 g), drained, 2 eggs, 2 slices bread, 1 cheese slice, 1 tsp mustard, 1 tsp butter, salt, pepper, hot sauce (optional).\n"
"Steps: 1) beat the eggs with a pinch of salt; 2) melt half the butter in one pan, scramble the eggs ~1 min, just set; 3) mash in the tuna, mustard and pepper; 4) pile the mix with the cheese onto the bread, close, brush the outsides with the rest of the butter; 5) toast 2-3 min a side, and on the second side drop 1 tbsp water in a free corner and cover with a lid or plate - the steam melts the cheese while the outside stays crisp; 6) press with the spatula, rest 1 min, cut diagonal.\n"
"Protein: ~45 g (tuna 25, eggs 12, cheese 5, bread 4). Ready in 10 min, one pan, hob only, from a student fridge + a canned-tuna tin."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
