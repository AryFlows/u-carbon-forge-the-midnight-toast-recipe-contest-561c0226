import os
from pathlib import Path

ENTRY = """Midnight Kopi Susu Toast
1 thick slice white bread or brioche
Pantry (4): 1 tsp salted butter; 1 tbsp sweetened condensed milk; 1/4 tsp instant coffee; a pinch of ground cinnamon.
1. Toast in a toaster or dry pan until edges shatter-crisp, centre soft.
2. Butter while hot so it melts into the crumb. Stir coffee into condensed milk till smooth, no grit; spoon over as glossy glaze.
3. Dust cinnamon last, eat at once: crisp edges, molten centre, milky sweetness snapped by bitter coffee — tiramisu-meets-toast in 3 minutes.
"""

def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
