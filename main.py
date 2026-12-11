import os

TEXT = (
    "Sauvage-inspired, not affiliated: an original DIY blend from public notes. "
    "For 10 ml concentrate: 30 drops Calabrian bergamot, 12 drops Sichuan pepper "
    "(10% in perfumer's alcohol), 18 drops lavender, 4 drops star anise, 40 drops "
    "ambroxan (10% solution), 10 drops vanilla absolute (10%), 6 drops cedarwood; "
    "you also need perfumer's alcohol, an amber bottle, droppers and a coffee filter. "
    "Mixing order: base first (ambroxan, vanilla, cedarwood), then heart (lavender, "
    "pepper, anise), bergamot last to keep the top bright; swirl, seal, and macerate "
    "cool and dark for 14 days, shaking daily. Dilute 2 ml concentrate in 8 ml "
    "perfumer's alcohol (20% parfum), rest 7 more days, filter if cloudy, and decant "
    "into a spray bottle. Safety: patch-test the inner elbow, wait 24 hours, stop if "
    "it itches; alcohol is flammable, so no flames, ventilate, and keep it from eyes "
    "and children; store cool, dark and upright, and use within 6 months."
)


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
