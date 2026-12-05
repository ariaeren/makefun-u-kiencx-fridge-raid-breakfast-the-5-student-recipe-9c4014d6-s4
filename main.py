import os

# Fridge Raid Breakfast: the judged artifact is one full recipe (gate: UTF-8, 1-1000 chars)
# written to /output/entry.txt. The recipe text lives in ENTRY (kit judge-gate readable form).
ENTRY = (
"Tuna Power Melt - 10 min, one pan\n"
"1 can tuna (~120 g), 2 eggs, 2 bread slices, 1 cheese slice, 1 tsp mustard, 1 tsp butter, salt, pepper.\n"
"1) Scramble the salted eggs 1 min in half the butter; 2) mash in tuna, mustard, pepper; 3) pile with cheese on bread, butter the outsides; 4) toast 2-3 min a side, splash 1 tbsp water, lid on till the cheese melts. ~45 g protein."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
