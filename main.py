import os

RECIPE = """Good Girl-Inspired Kitchen Perfume (30.0 g, 20%, ~36 ml)
Original beginner blend of Good Girl's 7 public notes; not a clone.
Heart: tuberose absolute 0.7 g, jasmine sambac absolute 0.6 g.
Middle: black coffee absolute 0.6 g, cacao absolute 0.6 g.
Base: vanilla absolute 1.5 g, vanillin (vanilla) 0.4 g, tonka bean absolute 0.8 g, almond accord 0.8 g.
Perfumer's alcohol (SDA 40B or 190-proof ethanol; no rubbing alcohol or vodka) 24.0 g. Total 30.0 g.
1. On a 0.1 g kitchen scale, tare a clean 50 ml glass bottle; stand sealed coffee/vanilla in warm water if thick. Weigh base, middle, heart, swirl 10 s after each.
2. Add alcohol, cap, shake 1 min; label/date.
3. Macerate 3 weeks cool, dark, swirling daily week 1, weekly after; rest 1 week. If cloudy, chill 24 h, coffee-filter, rest 48 h.
4. Patch-test one spray inside the elbow; wait 24 h, stop if red, itchy or burning. Avoid eyes and broken skin; flammable, keep from flames and children; never ingest; obey each supplier's IFRA skin limit."""


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe length out of range: {len(RECIPE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
