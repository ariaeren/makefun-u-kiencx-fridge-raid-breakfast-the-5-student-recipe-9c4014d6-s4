import os

# Fridge Raid Breakfast entry: writes the full recipe text to /output/entry.txt (gate: 1-1000 chars).
RECIPE = """Tuna Power Melt (1 serving, ~10 min, one pan, hob only)

Ingredients
- 1 can tuna, drained (~120 g)
- 2 eggs
- 2 slices bread
- 1 cheese slice (or 30 g grated)
- 1 tsp mustard
- 1 tsp butter + 1 tsp oil
- salt, black pepper, hot sauce (optional)

Steps
1. Beat the eggs with a pinch of salt. Melt half the butter in a pan over medium-high heat.
2. Scramble the eggs ~1 min, just set; tip into a bowl.
3. Add the drained tuna, mustard, pepper and a splash of hot sauce; mash everything with a fork.
4. Pile the cheese and tuna mix on one bread slice, close. Brush both outer faces with the rest of the butter and oil.
5. Back on the pan, low-medium: toast 2-3 min a side until golden. On the second side, drop 1 tbsp water in a free corner and cover with a lid or plate - the steam melts the cheese while the outside stays crisp.
6. Press with the spatula, rest 1 min, cut diagonal. Eat before the lecture does.

Protein: ~45 g (tuna 25, eggs 12, cheese 5, bread 4)."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(RECIPE)
