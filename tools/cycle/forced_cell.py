"""forced_cell.py SETTING TIER SET SEEDS : one cell of the set from a forced template set, when the free search has failed (RUNBOOK, step 5).
SET is a name in SETS below or a comma-separated list of template ids. Builds into scenes<TAG>; stops as soon as the cell exists. The record
keeps the forced set (regen.forced), so it rebuilds exactly. Measure a set first with yield_set.py: it answers in seconds."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import ROOT, WORK, TAG, PREV  # noqa: E402
import glob, json, time
sys.path.insert(0, ROOT); os.chdir(ROOT)
from scenegen import templates as TP
from scenegen.generate import build_one
from scenegen.library import Library
from scenegen.planner import USAGE

SETS = {
    # the tier-4 street. v0.29 to v0.31 (T4_street_s447752), and v0.32 forced (T4_street_s430752), with the jump that revision 30 keeps clear of
    # the ball in the tree
    "v031": ["bird_steals", "about_to_trip", "ball_in_tree", "dog_reading", "water_upward", "birds_flying", "sweep", "jump", "carry_bag"],
    # v0.28 (T4_street_s3438959), no jump and no watering
    "v028": ["bird_steals", "ice_cream_drop", "ball_in_tree", "about_to_trip", "dog_reading", "carry_bag", "birds_flying", "sweep"],
    # v0.44: v031 with the upward water (never in the street from revision 42, draw.WATER44) swapped for the square wheel
    "v044": ["bird_steals", "about_to_trip", "ball_in_tree", "dog_reading", "square_wheel", "birds_flying", "sweep", "jump", "carry_bag"],
    # v0.47: v044 with the walker about to trip swapped for the dropped ice cream. Under revision 44 the walker wants no post, tree or stall from a
    # body's width behind him to a body's width past his obstacle (templates.TRIP47), and the crowded street left him no such place: v044 failed on
    # 31 bases of eight sets each, every set on about_to_trip. Built on the first seed, 430752
    "v047street": ["bird_steals", "ice_cream_drop", "ball_in_tree", "dog_reading", "square_wheel", "birds_flying", "sweep", "jump", "carry_bag"],
    # v0.47, the tier-3 playground: the free search failed on 13 bases of 24 sets each. This first set (the playground design test's, with the
    # reading dog) placed but never landed in the band on six bases: too few content items for tier 3, and its inferences estimated near 0.43
    # against a band that ends at 0.38
    "v047play3": ["lost_balloon", "dog_reading", "slide", "kick_ball"],
    # v0.47: of fourteen sets measured with yield_set.py four placed in the band; this one, built on base 6043, holds three templates no other
    # cell of the v0.47 set has
    "v047play3b": ["lost_balloon", "seesaw_heavy", "bucket_hat", "bird_perched", "dog_playing"],
    # v0.53, the tier-4 garden. v0.51 and v0.52 had a jump beside a game of catch there (T4_garden_s577716), which revision 49 never plans
    # (templates.JUMP53), and the free search on v0.52's base failed. Of four earlier releases' garden sets measured with yield_set.py under
    # revision 49 (v0.45, v0.46, v0.47, v0.49, five seeds each from the seed each was built on), only v0.46's placed in the band, on two seeds
    "v046garden": ["blocked_hose", "ball_in_tree", "bucket_hat", "square_wheel", "birds_flying", "drink_bench", "paint_fence", "sweep", "cat_on_fence"],
    # v0.56, the tier-4 street. The free search failed on 46 bases (v0.55's 443887 first, then three ranges). v0.55's own set (bird_steals,
    # ice_cream_drop, ball_in_tree, sitting_on_air, square_wheel, feed_birds, carry_bag, sweep) did not place on eight seeds: the bicycle with
    # square wheels has an owner who holds it from revision 50, a ninth figure, and the man who sits on nothing and the carrier found no room.
    # With the dog that reads a newspaper in his place it placed in the band on one seed of six, 445887. (v047street with its jump: none of six.)
    "v056street": ["bird_steals", "ice_cream_drop", "ball_in_tree", "dog_reading", "square_wheel", "feed_birds", "carry_bag", "sweep"],
    # the tier-4 garden of v0.58: v0.46's set with the man who sits on nothing in place of the wheelbarrow with a square wheel. Wheeled by a
    # grown figure (revision 52, BARROW "H") the barrow needs a strip of about 430 px and a tenth figure, and the set placed on 0 seeds of 12
    # with the band (parked: 5 of 12); with sitting_on_air it places on 6 of 12, the cell's own seed 552986 among them (dog_reading: 5 of 12)
    "v058garden": ["blocked_hose", "ball_in_tree", "bucket_hat", "sitting_on_air", "birds_flying", "drink_bench", "paint_fence", "sweep", "cat_on_fence"],
    # v0.61 (new seeds and priors): the free search had failed on 34 bases in the street and 42 in the playground when these were built. The street
    # is v056street with the bucket hat for the square wheel and the perched bird for the fed ones (measured: 6 of 14 seeds). The playground
    # places on 1 seed of 14 (clutter and the inference band take the rest)
    "v061street": ["bird_steals", "ball_in_tree", "ice_cream_drop", "dog_reading", "bucket_hat", "bird_perched", "carry_bag", "sweep"],
    "v061play": ["bird_steals", "lost_balloon", "ice_cream_drop", "bucket_hat", "dog_reading", "bird_perched", "cat_sleeping", "carry_box"],
    # v0.61's park: the free search had failed on 31 bases. v0.60's own set with the bucket hat for the ball in the tree (measured: 1 of 14 seeds in the band)
    "v061park": ["sprinkler_package", "ducks_bread", "lost_balloon", "dog_reading", "bucket_hat", "bird_perched", "dig", "goat_grazing"],
}
setting, tier, name, seeds = sys.argv[1], int(sys.argv[2]), sys.argv[3], [int(x) for x in sys.argv[4].split(",")]
forced = {"modules": [], "contradictions": [], "events": []}
for t in SETS.get(name) or name.split(","):
    c = TP.ALL_TEMPLATES[t]
    forced["modules" if c in TP.MODULES else "contradictions" if c in TP.CONTRADICTIONS else "events"].append(t)
print(name, forced, flush=True)
OUT = f"scenes{TAG}"
lib = Library()
for seed in seeds:
    if [f for f in glob.glob(f"{OUT}/T{tier}_{setting}_s*.json") if not f.endswith("_iso.json")]:
        print("FOUND_ELSEWHERE", flush=True)
        break
    USAGE.clear()
    t0 = time.time()
    rec, sc, fin = build_one(lib, tier, setting, seed, OUT, forced=forced, max_tries=8, log=lambda *a: None)
    print("seed", seed, f"{time.time() - t0:.0f}s", "OK " + rec["name"] if rec else "FAILED " + json.dumps(fin)[:400], flush=True)
    if rec:
        break
print("SEARCH_END", flush=True)
