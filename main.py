import os
ENTRY = "3 min, 42g protein: mash tuna with Greek yogurt, sriracha, soy, lemon; fold in chopped boiled egg and cucumber, pile on hot rice, shower sesame and spring onion."
LIMIT = 180
def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert len(ENTRY) <= LIMIT, len(ENTRY)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")
if __name__ == "__main__":
    main()
