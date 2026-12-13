import os

TEXT = """Pink Citrus — Coco Mademoiselle-inspired, one 30 ml spray
Need: 30 ml glass spray bottle, droppers, 25 ml perfumer's alcohol (or 96% vodka).
1. Base first: 8 drops patchouli, 4 vetiver, 10 vanilla, 12 white musk (fragrance oils).
2. Heart: 14 drops May rose, 12 jasmine, 8 lychee fragrance oil. Swirl 30 seconds; this pink heart bridges to base.
3. Top, first half: 8 drops sweet Sicilian orange, 7 bergamot. Add alcohol, cap, roll gently 1 minute — never shake hard.
4. Rest overnight in the dark. Add the reserved top (8 orange, 7 bergamot), roll again, wait 2 hours. Too sharp? +2 musk, +2 vanilla. Too sweet? +2 bergamot.
Patch-test, spray once: orange-bergamot sparkles, rose-jasmine-lychee blooms, patchouli-vetiver settles into vanilla musk. Keep from flame; use within 6 months.
"""

out_dir = "/output" if os.path.isdir("/output") else "out"
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
