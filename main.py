#!/usr/bin/env python3
"""
Silky Chawanmushi, No Pan
=========================

One egg is usually treated like a problem of frying.
People argue about edges, crispness, yolk color, and pan heat.
This entry takes the opposite road entirely.
It borrows the quiet logic of chawanmushi, the Japanese steamed custard.
In that dish an egg is not browned at all.
It is loosened, seasoned, diluted, and set very gently.
The result should tremble rather than stand up and shout.
A mug makes the whole thing feel like breakfast, not ceremony.
Warm dashi is the upgrade that does the real work.
Plain water would thin the egg, but dashi brings savory depth.
That depth makes a single egg taste like a course, not a compromise.
Warm liquid also helps the mixture come together smoothly.
Cold liquid can leave streaks and uneven pockets behind.
Whisking in the mug keeps the cleanup story honest.
There is no bowl to rinse and no pan waiting in the sink.
The spoon goes in, the custard gives way, breakfast is done.
Microwave bursts matter because custard hates violence.
Long blasts boil the edges and turn silk into sponge.
Short bursts let the center catch up without curdling.
Each pause is a small act of temperature diplomacy.
The surface should look glossy and barely set.
A gentle jiggle is the signal, not a firm bounce.
That texture is the luxury the line promises.
Spoonable is a better word than fluffy for this idea.
Fluffy belongs to omelets and diner scrambles.
Silky belongs to custards, puddings, and quiet mornings.
Most one-egg upgrades chase crunch or cheese.
Chili crisp adds heat, cheese skirts add drama, both need a pan.
This angle skips the frying-pan arms race completely.
No oil splatter, no stuck whites, no scraping.
The mug is both mixing vessel and serving cup.
That double duty is part of the charm for small kitchens.
Dorm rooms, offices, and tired weekday mornings all qualify.
A kettle, a mug, a microwave: that is the whole station.
The flavor reads adult without asking for specialty shopping.
Instant dashi is a pantry staple in many homes already.
Even a small amount changes the egg from plain to brothy.
Umami makes the custard taste longer than it is.
One egg becomes several spoonfuls instead of two bites.
Stretching volume with seasoned liquid is the clever trick.
It feels generous while staying honestly one egg.
The line keeps its verbs in kitchen order.
Whisk first, microwave second, spoon last.
Warm dashi appears before the mug, so the method is clear.
Short bursts warn the reader away from rubbery custard.
No pan to wash lands as the practical punchline.
Luxury and laziness rarely share a sentence this neatly.
That tension is exactly what an upgraded breakfast should sell.
It is not a bigger breakfast, it is a softer one.
It trades sizzle for steam and browning for broth.
The final text stays under the character limit.
Every word either instructs, textures, or tempts.
Nothing is spent on garnish lists or serving theatrics.
The reader can picture the mug before finishing the line.
That instant picture is what makes the entry work.
"""

import os

TEXT = (
    "Whisk it with warm dashi in a mug and microwave in short bursts: "
    "silky chawanmushi custard, spoonable luxury, no pan to wash."
)


def write_entry() -> str:
    """Write the one-line entry exactly, with a single trailing newline."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
    return path


def main() -> None:
    write_entry()
    print(TEXT)


if __name__ == "__main__":
    main()
