"""Scene under construction: cast binding, placement helpers, elements and items.

Templates call these helpers in two phases:
  bind(sc)   choose families and the variants they need (no geometry yet)
  place(sc)  position everything from the rendered manifests, add drawn extras and items
"""
import math
import random
import sys

import numpy as np

from . import draw as D
from .library import Placed, looks_at, vid
from .settings import build as build_setting

ADULTS = ("adult", "older_adult")
GROWN = ("adult", "older_adult", "teen")
KIDS = ("child",)
YOUNG = ("child", "teen")


CLOSED_EYES = ("content", "happy", "laughing", "sleepy")
EYES_MAY_CLOSE = {"jump", "jump_tuck", "cheer", "sit_swing", "clap", "sit_clap", "sit_ground", "eat_apple", "sit_apple", "eat_ice_cream",
                  "sit_ice_cream", "walk_ice_cream", "drink", "sit_drink", "lie_down"}
# v0.15 (revision 13): poses that bow the head over a task; their "focused" face, half-lidded and seen from above,
# read as closed eyes ("the sweeping boy's eyes look closed or squinting"), so they look on with the plain face
HEAD_DOWN_TASKS = {"sweep", "rake", "sweep_giant_fork", "dig_lift", "kneel_plant", "water_plants", "water_pan", "hose_spray",
                   "paint", "push", "sand_build", "feed_birds_low", "fish", "hang_washing", "photo"}
# v0.16 (revision 14): readers bow the head over the page in the same way ("the boy's eyes look closed or downcast ...
# reading intently ... or dozing"), so they too read with the plain, open-eyed face
READING_POSES = {"sit_read", "walk_read_open", "walk_read", "seesaw_low_read", "read", "sit_air_read"}
# v0.16 (revision 14): poses that walk or run somewhere; the ground just ahead of the leading foot stays clear of other
# events' people, animals and things ("child walking toward the ladder might bump into it", "girl and dog walking toward
# the hose ... might trip over it": an unintended "about to happen" beside the real ones)
WALK_POSES = {"walk", "walk_dog", "walk_barrow", "walk_bag", "walk_box", "walk_basket", "walk_balloon", "walk_ice_cream", "walk_umbrella",
              "run", "push", "carry_box", "carry_bag"}

# where free-standing characters prefer to go: big, near the front in Tier 1; smaller, further
# back in Tier 4 (cue size is one of the model's radicals)
FRONT_BIAS = {1: 0.65, 2: 0.40, 3: 0.12, 4: -0.30}


class PlacementError(Exception):
    pass


# Placement revision. 1 = the rules the first v0.5 pictures were made with; 2 adds the structure check
# below at placement time (a person may not be put where a slide, swing, tree, bench, lamp or other
# standing structure would cover or back their head, or cross their body), plus three template fixes;
# 3 keeps the air under a lost balloon's string free of other people and paints the fence boards
# themselves (not a see-through panel over the fence); 4 (v0.6) adds clearance around heads and hands,
# keeps people's bodies out of structures they do not use, and keeps the air under a loose string clear
# of structures as well as people; 5 (v0.7) redraws the six templates the v0.6 screen could not read
# (fork sweeping, heavy seesaw, bird stealing, feeding the birds, lost balloon, jumping) and keeps
# owner-less props, free-standing bicycles and aimless photographers out of the pictures; 6 (v0.8)
# redraws the giant fork as cutlery and fixes the other templates the v0.7 screen could not read
# (stalking cat, dog wanting a walk, bird stealing, sandbox, grazing goat, waving, lost balloon, rain
# coming) plus the seesaw tilt, the sand toys and the paint-track paws; 7 (v0.9) redraws the four
# templates the v0.8 screen could not read (heavy seesaw, dog begging, about to trip, lost balloon) and
# fixes the oddities it reported (sprinkler without a hose, painting without paint, a wheelbarrow with
# one handle, a swing rider off the seat, matching balls of different events, standing on the slide);
# 8 (v0.10) redraws the dropped ice cream and fixes the placements the v0.9 screen and its retest
# found (a fork sweeping on stepping stones, a floating box by the house, a walker and a fence cat by the
# clothesline, a bird over a roofline, an upward stream at an awning, the child at the foot of the slide,
# a small sleeping cat, the duck and the bread) and the oddities it reported (a stepping stone behind a
# lying dog, an outsized sandwich, a teenager on a seesaw barely tipped, a photographer from behind);
# 9 (v0.11) fixes the five templates the v0.10 screen could not read (a waver at the house corner, the
# ball in the tree beside a blowing hat, a kite drawn in front of the canopy, a storm pointer under a
# tree, a play bow facing a wheelbarrow) and the oddities it reported (the smaller child down on the
# seesaw, a basket over the sitter's legs, the dustpan apart from the heap, a hat against the wind);
# 10 (v0.12) redraws the five templates the v0.11 screen could not read (a kick read as a bat, a digger
# read as resting, a play bow read as a stretch, a floating box low against the fence, a square wheel
# read as a box in front of the wheel), each refined on its own before going back into the scenes, and
# fixes the oddities it reported (a detached slide ladder, a squashed bicycle, outsized
# pecking birds, people on the pond's edge, a dog behind the house corner), with ground shadows under
# the wheelbarrow, the bicycle and the kicked ball; inspecting the set added the play bow and the square-wheeled
# object off the sandbox, the blanket and the pond's rim, the hole inside the picture, and the storm pointer
# apart from anything up in a tree or the sky.
# 11 (v0.13) redraws the one template the v0.12 screen could not read (an animal on the hose read as "on or
# right next to" it, the stopped water as "not turned on yet") and the half points and oddities it reported
# (a stalking cat "or just running past", sleeping pets read as collapsed, a floating box's far shadow, a kicked
# ball heading for a child, a throw arcing at a cat on the fence, leaves pasted on a kite, a gust with balloons
# hanging still, a square-wheeled bicycle with no stand, a girl at the seesaw's raised end, a long pram handle,
# a child kneeling on the sandbox rim, a fence bird keyed as pecking the ground), each refined on its own first;
# the design tests added the hose's ground run kept clear of feet, open ground round a curled-up sleeper, the
# sleeping dog nearer the front, the pram clear of the market stall and the gust stripping leaves off the tree;
# inspecting the set added the flying kite clear of the clouds, nobody beside the ladder that leans on nothing,
# and no perched bird on the branch of a tree with something caught in it.
# 12 (v0.14) redraws the three templates the v0.13 screen could not read (a stalking cat read as "running toward"
# the bird beside a passing girl, a girl stuck up on the seesaw read as "nothing wrong there", a child's wave read as
# "waving or listening") and the oddities it reported (a girl seemingly on an empty seesaw, a square-wheeled bicycle
# standing on its own, wind that moved only the hat, a ball drawn on top of the tree, a kite string meeting the tail,
# the black cat asleep, an outsized dropped scoop, a lead round the dog's middle), each refined on its own first.
# 13 (v0.15) aims the wave only at someone going about their day and fixes the v0.14 oddities (a bucket beside the
# walker's line, still washing beside a kite, the garden's bush, bird table and swing frame, hoses across paths, closed eyes
# on chores, a lost balloon of another child's colour, a bird in a crown with no branch, sleepers in the street).
# 14 (v0.16) fixes the three templates the v0.15 screen failed (a stalking cat with a second cat on its fence and a
# pointing hand beside it, a girl stuck on the seesaw read as playing, a fence bird under the clothesline) and the
# oddities it reported (people at the back too big for the playground's railing, unrelated figures over each other's
# feet, walkers heading into other events' things, a catch arcing over the catcher, readers' downcast eyes).
# 15 (v0.17): the v0.16 screen's oddities (the sprinkler's drops above the box it soaks, a bird on the playground
# railing in front of the slide, a pram's lane stopping short of figures just behind it, figures touching a bench or the
# pond's rim at the same depth, things cut off by the picture's edge) and a photographer only ever with someone to
# photograph; inspecting the set added no empty picnic blanket and the sprinkler's spray kept off the blanket.
# 16 (v0.18): the v0.17 screen's failure and oddities: a waving hand kept clear of the backdrop's outlines and no waver at
# the far back (a small girl's raised hand on the hedge line read as "holding a string"), a body gap between figures of
# different events at the same depth (two "squashed together, one partly inside the other"), the ground behind a catcher
# kept clear, fillers well inside the frame, and a duck's wake kept off figures; inspecting the set added no sprinkler
# under the storm clouds of a rain warning, a fishing line and its float kept off figures, and no picnic in a picture
# with the soaked box.
# 17 (v0.19): the v0.18 screen's four failures and its oddities: no reader walking with a book under a gust of wind and
# none at the far back (open pages beside wind lines read as "a newspaper ... or papers in the wind"), the stalking cat on
# the fence close to a bird perched there (well over a cat's length off, it read as walking along the fence), no hose
# reel beside the frying pan (beside a reel it read as "a hose nozzle"), motion lines behind a runner ("striding or
# jogging"); a gap between a person and the thin parts of standing structures and the stall's legs (a woman "tightly
# overlapping the lamp post", a photographer "inside the swing frame"), the begging dog clear of the eater's legs, the
# child under a ball stuck in a tree, the kicked ball just ahead of the foot, the painted boards in front of the brush,
# and water from a hose or sprinkler drawn unbroken (dashed, it was "a dotted line"); inspecting the set added no hand
# over the stall's crates of fruit (a runner's hand on the apples looked like snatching one), and a runner and the
# runner's motion lines clear of the stall; and searching the set, never the playground's seesaw with its bench (the
# seesaw stands right in front of it, so with the gap from thin parts nobody could sit there).
# 18 (v0.20): the v0.19 screen's four failures and its oddities: no ice-cream eater beside the dropped ice cream
# (walking toward the boy who dropped his, "maybe to share it"), and no runner either ("could have bumped the child");
# no bird above or beside a jumper's raised hands (read as reaching for it); no watering can left on the lawn beside the
# frying pan, and the water from a can, a pan or a hose landing inside the flower bed; the garden's wheelbarrow standing
# on its wheel and legs ("very flat ... no visible legs"); the blown empty swing seat inside its frame; the dug hole
# clear of the path, the leaning ladder clear of the pond and animals' feet clear of the sandbox frame.
# 19 (v0.21): the v0.20 screen's oddities: no road worker in the hi-vis vest in a home garden; a dog bowl only beside a
# dog or cat; heads clear of the washing on the line, and no fence painted behind it; no hose reel beside a watering
# can, no spare can beside a hose, one hose per picture, and a can's water further into the bed; people and animals
# clear of the pond's cattails and rim; figures of different events up to about 80 px apart in depth kept off each
# other's heads; and a kick's line clear of the sandpit and of people further off.
# 20 (v0.22): the v0.21 screen's three failures and its oddities: no frying pan in the street (held against a grey shop
# door at a planter it read as "a grey watering can"); a jumper clear of standing structures behind (in front of the
# fruit stall he read as standing with his arms up); a leaning ladder whose top rises above the lawn's far edge, clear of
# other uprights' feet (on open grass it read as "standing ... or lying flat"); nobody's feet over another event's thing
# on the ground (a boy's foot on a wheelbarrow's handles: "about to trip over" them); nothing on the ground ahead of a
# reading walker past the obstacle meant for her (a sleeping cat, a bicycle), no flower bed or rock anywhere on a
# runner's line, and a kick's line clear of people further back too; and a sprinkler's hose that never runs straight
# off the bottom of the picture ("like a stiff pipe"), nor across the legs of anyone just in front of it (added after
# inspecting the probes: a begging dog drawn as if standing on it). A jumper also stays in the front half of the ground
# (design tests: at the back the gap under the feet was too small to read).
# 21 (v0.23): the v0.22 screen's oddities: the reading walker's obstacle a full step ahead of her leading toe (25 px ahead
# it lay "to the side of / slightly ahead of" her); no runner and other mover heading straight at each other on one line
# (a runner and a woman with a pram "might bump into each other"); no duck at an angler's float or on the line ("might go
# for the bait or get tangled in the line"). After the design tests: a runner's lane deeper behind her line (a cat stalking a
# bird just outside it was what she seemed to run at), and no duck facing an angler's float; and after their second round, a
# runner 50 px clear of any other mover beside her on her line (running past a man with a pram, "almost touching").
# 22 (v0.24): the v0.23 screen's oddities: a sleeping animal clear of any walker's feet on both sides, not only ahead of
# him (a cat 50 px behind a walking man's back foot, "right by his feet, so he could trip over it or step on it"); and in
# the park and on the playground, nobody on the ground in the last strip before the horizon (a figure there was "drawn as
# large as foreground people ... as if walking on the hilltop", four pictures, all with the feet within 75 px of it).
# 23 (v0.25): the v0.24 screen's oddities, each chosen on the bench (vision/isolation_v025.md): the bird at the sandwich 0.8 of its
# size and the sandwich smaller with it ("about as big as the sandwich", "a blue kettle or jug"); and the newspaper drawn behind the
# dog with no paws painted over it, so the dog's own paws rest on it ("white gloved hands", "stuck onto" the paper).
# 24 (v0.26): the v0.25 screen, each drawing chosen on the bench (vision/isolation_v026.md): a heap of leaves at the sweeper's broom ("no visible
# rubbish or leaf pile for the old man to sweep"); the dog at the door with open eyes ("with its eyes shut", its wish never stated); a heaped
# sandcastle, back from the sandbox's front rim ("a cardboard or wooden model", "its base seems to overlap the wooden frame"); bread-coloured
# crumbs ("small stones or tiny fish"); a pale photo on the newspaper with no outline ("a dark square ... something the paw is holding"); and
# nobody up against a lamp post, in front of it or beside it ("the post looks almost as if it grows out of his shoulder").
# 25 (v0.27): the v0.26 screen, each drawing chosen on the bench (vision/isolation_v027.md): a hose rising to the fist from just under it, from the ground close by ("seems to end
# at a rounded tip near her hip", "like a stiff loop standing in the air"); a lumpy heap of soil ("a neat flat-bottomed dome", "a thin brown arch"); two short drips on the soaked
# box (running down its front they read as slats: "a wooden crate"); nobody sitting on air at a path's edge ("sitting in mid-air or on the edge of the path"); and a duck's wake
# kept on the water ("wake lines run past the pond edge onto the grass").
# 26 (v0.28): the v0.27 screen's one failure and its named oddities, each drawing chosen on the bench (vision/isolation_v028.md): the begging dog at the end of the bench the eater sits nearest, its gaze on the
# food, and nobody else near it, now or later ("could be hers, begging from her bag", "or be watching the kite"); shadows from the figure's own footprint ("a very wide oval, much wider than the puppy"); one shadow
# under the whole seesaw and its riders further in ("the girl has none of her own", "almost past it"); a burst splat for the fallen ice cream ("a pink hat or a pink frisbee", "flying saucer"), the dog's mouth over it;
# no walking with closed eyes ("Walking with eyes shut is slightly odd"); a beach ball on a branch that grows from a fork at the top of the trunk ("a blue planet-like sphere", "a small bare branch drawn on top of the
# crown"), and a bird's branch the same way; and one bin to a picture ("two bins so close to each other seem like more bins than the scene needs").
# Every record stores the revision it was made with, so it can be rebuilt exactly.
# 27 (v0.29): the v0.28 screen's failures and named oddities, each drawing chosen on the bench (vision/isolation_v029.md): the sleeping dog lying three-quarters with its chin on its paws ("sniffing the grass, lying
# down, or curled up asleep"); the duck with its head bent over a crumb, so eating is drawn ("swimming towards those crumbs"); the dog beside the door and turned to it, its lead hanging from its mouth, its tail in ("sits
# with a red lead in its mouth"); a wide box across the walker's line, a little nearer ("might pass beside it"); a slack hose, and one line from the fist to the ground ("like a rigid pipe", "could read as a post"); a
# slimmer swelling with no highlight on the stopped hose ("a separate slug-shaped object"); a fish on a limb, well out from the trunk ("pasted onto the leaves"); and rules for readings that excused a contradiction: no
# ladder within 160 px of a lamp post ("meant to lean on the lamp post"), no soaked box with a second box ("the two boxes look similar"), no bucket on the head under storm clouds ("a makeshift rain hat").
# 28 (v0.30): the v0.29 screen's named oddities, each drawing chosen on the bench (vision/isolation_v030.md): the hose hanging from the fist as a rope hangs and running on up to the fist in front of the figure, for the
# square piece over the joint ("seems to stop at about waist height, then the part at her hands starts again"); the fish's limb with no other arm, and so no tuft ("looks detached from the rest of the crown"); the
# thrown crumbs only on the water ("several crumbs lie on the grass past the pond edge"); and the end of the hose lying on the grass with its nozzle on, when nobody has the hose, and gone when somebody has
# ("only a short stub of hose joined to nothing", "a short second stub of hose curls by the reel").
# 29 (v0.31) seats a seesaw's riders astride the plank, the far leg behind it and the rest in front, and raised so the hips rest on it ("the man's legs appear to go through or around the plank"); the castle further from the
# spade, so the hand and the spade show ("the hand and castle merge a little"); the reel down and to the left, off the bed's edge ("partly overlapping the edge of the flower bed"); and no washing under storm clouds ("taking it down because of the coming storm").
# 30 (v0.32) raises the seesaw's handle as far as a rider who grips it sits, since revision 29 raised her onto the plank and not the handle (her fists "a little
# above the handle rather than clearly around it"); keeps watering by can or hose to a clear sky ("could be read as ironic or pointless"); and keeps the jumper
# 200 units from a ball or kite stuck in a tree ("could be trying to reach the ball or just cheering"). The box held on the forearm is the cast's (vision/isolation_v032.md).
# 31 (v0.33) draws no kick arcs by the stuck rider's feet, as the calling pose and the raised handle now say she is stuck (the arcs under her feet
# made her look "as though she is hovering slightly above the plank"); keeps anything scored above a storm pointer's fingertip 100 units from it,
# whichever way the arm points (a woman pointing at the clouds from right under a cat on the fence was read as "pointing upward at the cat"); and
# draws no hose spraying in a windy picture ("the wind is strong enough to blow a cap off, but the hose water is not bent by it"). vision/isolation_v033.md.
# 32 (v0.34) keeps a can, a pan and a sprinkler out of the wind as well as the hose ("Despite the strong wind, the water from the pan falls fairly
# straight"), and asks for the wind template itself, where revision 31 asked for any template claiming the "wind" tag, which the kite, a thing
# stuck in a tree, the storm pointer and the floating box claim only to keep away from it; and keeps the storm pointer's cone clear of the washing on
# the line ("at the washing on the line (or both) ... roughly between the two"). The woman in yellow's long hair is the cast's (vision/isolation_v034.md).
# 33 (v0.35) swings the child on the swing out 12 degrees about the beam, the seat, the ropes and the child together, the motion arcs trailing back
# toward the bottom of the swing, away from the path, the frame redrawn wider on that side so the seat stays clear of its legs ("The swing ropes
# hang straight down (at rest) even though motion lines suggest movement", in five screens running; vision/isolation_v035.md; widened on both
# sides, a leg stood on the path again; an empty swing keeps its frame); and keeps a pile swept or raked out of the wind ("yet
# the woman's pile of leaves stays neatly in place"), as revision 32 keeps water out of it.
# 34 (v0.36) takes the washing off the line in a storm pointer's picture, the line left empty (kept out of her cone, it was still offered, twice on
# one seed: "could be pointing at the dark clouds (rain coming) or at the laundry on the line"), and refuses a storm pointer where someone hangs
# the washing up; and keeps the box round every face 16 px clear of the garden gate's knob ("It could be a hair bun, or it could be the gate's
# knob"). The box is drawn round the eyes and mouth, so the back of a head in profile can still reach the knob: it did on v0.36's picture 73, the
# picture that asked for the rule, unchanged since v0.35 (vision/flaws_v036.md). The grandfather's white moustache and the bucket sat higher, so that his hair shows below its rim, are the cast's (vision/isolation_v036.md).
# 35 (v0.37) measures the knob against the drawing: no pixel of a person's mask, hair, hands and props included, within 16 px of the knob's edge
# (revision 34's face box left the back of the sweeper's head over it, and a third screen read it as "dark hair in a bun"); and keeps a sweeper's
# heap, and the fork sweeper's dustpan with it, as a thing on the ground that no one else's feet stand on, whichever of the two is placed first
# (with the washing off the line, the storm pointer placed again and "Pointing woman's feet seem to stand on the red dustpan"); draws no
# clothesline in a storm pointer's garden, posts and all, as revision 19 does for the painter and the hose (the empty line was offered in the
# washing's place, "could be pointing at the storm clouds or at the empty washing line", and rebuilt off the dustpan she pointed up through its
# post); and sets the street's spare crate 50 px nearer the viewer, clear of the fruit stall's right leg ("It looks slightly as though the leg
# is standing on it").
# 36 (v0.38) sets a basket of washing on the grass at the hanger's feet, measured from her drawing, on the side she faces or else behind her heels,
# between the line's posts and clear of others' feet, and drips the shirt she pins up, the jeans beside it and the sleeve over the basket's rim
# (three screens had a reader who could not tell her hanging the washing out from taking it in, "there is no laundry basket to show which";
# vision/isolation_v038.md; with the shirt alone dripping, the first design test read the drops as "falling toward a wooden laundry basket ... so
# the dry laundry may be about to get wet"), with no filler basket beside it; and keeps a cat off the fence in a storm pointer's picture, the cat walking the fence re-picked and the stalking cat on the ground, and a bird perched in a storm pointer's garden dropped from the plan
# ("The man in green could be pointing at the storm clouds, or up at the cat or something on the fence", three screens on one picture).
# 37 (v0.39) draws a template's animal at more angles than profile (templates.ANIMAL_YAWS: 45 and, where no direction is needed, 135 beside 90;
# Sam: "overly profile to the camera"), an isomorph's animals at its partner's yaws; draws the broom's heap and the raked pile for summer, cut grass
# and twigs and a few brown leaves (draw.HEAP39; "autumn leaves under green trees", seven pictures from five readers); and keeps the ball of a game of
# catch five of its widths short of the catcher's hands ("the ball sits right at the woman's hands"). The cast's figures and animals are redrawn
# (builder 0.39.0, vision/isolation_v039.md).
# 38 (v0.40) draws the broom's heap and the raked pile of dry leaves, leaf-shaped, and twigs, by the bench (draw.HEAP40 "D"; v0.39's green leaves were
# "a little odd for raked fallen leaves", five pictures from four readers; cut grass read as "a green dustpan", dry ovals as "seeds, nuts, beans");
# draws the goat's tuft just ahead of its muzzle and behind its head, with a few blades running from its mouth into it (templates.TUFT40; "hard to tell
# head from tuft", three pictures); and keeps an ice-cream eater's figure at least
# templates.ICE40 px tall (the only two half marks of 20 were eaters under 150 px at the back: "something small and pink"). The cast's reach for a
# blown hat, the hose held in two hands, the goat's graze and the walking front foot are redrawn (builder 0.40.0, vision/isolation_v040.md).
# 39 (v0.41) hangs the floating box level, its draws kept (templates.BOX41; tilted, it was "tilted as if tumbling" and offered as "falling or thrown
# in", two pictures of three); and with a heap of dry leaves drawn, turns the setting's trees, clusters of ochre and rust leaves over their crowns
# (templates.SEASON41; "brown autumn leaves, while all the trees and hedges are fully green", five pictures from three readers, the third drawing of
# the heap to draw it).
# 40 (v0.42) tethers the grazing goat, a rope from its collar to a peg in front of it (templates.GOAT42; "a goat in a public park is unusual", seven
# pictures); draws the songbirds and the duck at 45 as well as 90 where they need no direction (templates.BIRD42, ANIMAL_YAWS40); crimps the stopped
# hose where the paw stands on it (templates.KINK42; "I cannot see a clear kink, so it could also simply be turned off"); and keeps anyone else with an
# ice cream out of a wider zone round the begging dog (templates.BEG40; "I can't tell who the dog is begging from ... Both have ice cream"). After
# v0.42's screen it also keeps the square-wheeled bicycle or barrow clear of the stall and the bench (in front of the stall's legs, the bicycle was
# "parked against the stall", and square_wheel fell under the gate).
# 41 (v0.43) keeps the reading dog out of a zone round the trip's walker and box and away from anyone reading as they walk (templates.TRIP43; in v0.42's
# picture 51 it sat just behind the boy reading as he walked, and the box "has no obvious owner or purpose"); draws the reading dog's paper with its
# foot on the ground or laid flat under the paws of a dog lying down (templates.READ43; held up by the paws alone it "stands upright on its own");
# puts a dog, not a goat, on the stopped hose (templates.HOSE43; a goat in a back garden was "unusual"); draws the stalking cat at 90 only, not 45
# (templates.CAT43; at 45 its legs "bunched together in a tangle of lines", at 135 as well on the bench), with a gap between its front and the bird
# (in profile its face was "right up against" the bird, "it already has the bird at its mouth"); closes the begging dog's mouth (templates.BEGX43);
# and draws the goat's rope slack, keeps room for its peg in front of the goat and never leaves it untethered (templates.TETHER43; the rope was "a
# J-shaped hook or walking-stick handle", and at the picture's foot every peg fell off the edge).
# 42 (v0.44) sits the reading dog up again, its paper hung from its raised forepaws by the top edge and tilted, its far side sagging, the dog in
# reading glasses, in the front half of the picture, off the path, 400 px from any other dog and always the tan dog, so never with the dog by the door
# (templates.READ44; lying over a paper on the ground it was "lying on an open newspaper" in four of five v0.43 pictures, and small, far back or on
# the path in all five); hangs the waiting dog's lead, yellow, from its mouth to a loop clear of the ground (templates.LEAD44; red on the red collar
# it was "attached" to the collar, green "a garden hose"); grazes the goat in the park only, never at 135 (templates.GOAT44; "unusual" in gardens,
# "possibly a sheep" from behind); keeps the stalking cat its own length clear of a tree (templates.CAT44; before a dark canopy its face was a blob);
# floats the lost balloon high on a long string, its curled end clear of everything (templates.BAL44; the end landed on a handlebar, the hedge);
# and draws the upward water as a tapering ribbon, never in the street (draw.WATER44; "like a bent tube" before the slate shop door).
# 43 (v0.45) ends the lost balloon's string well above the reaching hand (templates.BAL45; a finger's width above the fingertips the child was
# "holding the string by its very tip"); paints the board under the roller from below the roller down, so the blue roller lies on bare wood
# (templates.PAINT45; blue on the blue board it was lost, look review of v0.44); puts a patch of dug soil where the planter's trowel meets the
# ground (templates.PLANT45), a loaf and a bottle in the picnic basket and a plate with a slice of watermelon on the blanket (templates.PICNIC45;
# the picnic had no food); keeps the goat's peg clear of every standing structure (templates.TETHER45; one stood against a bench's top rail); and
# sets a swimming duck in the water, its body cut along a waterline, a ripple round it, no ground shadow (library.SWIM45; "the duck stands on
# the water"). After the bench's first readers it also stands the fence painter a step further forward until the roller lies well below the boards'
# tops, keeps the lost balloon's curled string end clear of a fence's top line, and draws the slide's ladder as the frame's own end, in the frame's
# red (settings.SLIDE45; the slate ladder across the red upright was "separate from the frame"). After the design tests it lays the balloon's
# string end nowhere on a railing (templates.RAIL45; under the lower rail it was "a small curl/hook") and stands the bird table's post in a tuft of
# grass blades (settings.FOOT45; the flat oval was "unexplained"); and the lost balloon's string hangs in a slow wave with no curl at its end
# (templates.CURL45; the curl was "a hook rather than a loose end"). After a look at the set's first garden isomorphs it lifts that string's end
# clear above the garden's wooden fence, on to the hedge (templates.WOOD45; on the boards the string ran down a board gap and ended at a rail).
# Revision 44 (v0.47): the reading dog is a pose of its own in the cast, sitting up with an open paper held in both paws below the muzzle
# (templates.READ47; hung flat from the raised paws the paper was read as carried in the mouth, v046 pic_53). The paper is part of the dog's own
# drawing, so the scored newspaper draws nothing and is measured as a part of the dog (compose.measure, element key "part_of"); its shadow is
# cast from where it sits, not from the paper held out in front (library.SHADOW47). The dog on the
# hose is a pose of its own too, in profile and facing the reel, standing still with its near forepaw flat on the hose where the water first
# meets it, the hose swollen short and round against the paw and thin past it, no drop at the nozzle (templates.HOSE47; the dog square on the
# hose's line "may be standing on the hose or just in front of it", and on the bench a dog in mid-stride was walking over it). Nothing upright of the setting stands behind the walker who is about to trip (templates.TRIP47; a bird table's
# post at his back was read as what he was heading for). The fork's sweeper has a low ragged heap of pale dust and grit at the tines and an
# open dustpan beside it, all on the paving (templates.FORK47; with the pan on the lawn he was "digging into the ground", and on the bench a
# round heap with a leaf at each end was a small animal). The thief bird stands by its beak, the tip
# in a deep bite, both feet on the seat, and the reader sits turned away so that the sandwich lies behind the reader's back (templates.STEAL47;
# the bird was "perched right beside it", the sandwich could read as on the lap). A stalked bird that pecks has seeds at its beak
# (templates.SEED47), and it is stood by the gap between the cat's front and itself, not by the distance between the two ground points
# (templates.GAP47; with the v0.47 pecking bird, which reaches further forward, the old draw gave the asked gap on no seed outside the garden).
# The lost balloon's string ends nearer the reaching hand (templates.BAL47). The upward water is one stream of a pour's width from the spout to its
# round top, with no drops beside it (draw.UPW47; thinned to its top with drops off both sides it was "more like a spray than a pour"). The
# fence painter stands so that the roller's middle lies on the middle of its board, above that board's wet paint (templates.PAINT47; at a
# board's edge it was "well away from the blue part").
#
# Revision 45 (v0.48): the cast is drawn anew (builder 0.48.0: the head an egg and not a ball, a face and a hairline of its own, a side view's
# own face, one flat tone; the animals' bodies and limbs), so every figure's box and anchors are new. One rule of the scene's own
# (vision/flaws_v047.md O2, carried from v0.45 and v0.46 and in five pictures of v0.47's screen: "His legs overlap the pond outline, so he
# could be read as standing at the water's edge or just in front of it."; "at a glance he can look as if he is at or in the pond edge"):
# a person in front of the pond stands far enough down the picture that the legs are clear of the water: the hips, half the figure's height
# above the feet, lie below the pond's near edge at the figure's own place (POND48; revision 10 and 19 had kept only the feet off the rim,
# 70 px below it, and a grown figure's legs are twice that).
# A second rule, found on my own look at the set before any reader had it (REEL48): no animal on the ground stands over the garden's hose reel
# or over the end of the hose that hangs from it. In a tier-2 isomorph the begging dog sat up in front of the reel with its head on the reel's
# drum, so the drum was a ring behind the head and the hose's end a thing coming from the neck. The reel's own "blocked" patch keeps feet off
# it; a sitting dog's head is as high as the drum.
#
# Revision 46 (v0.49): the people's heads are drawn anew (builder 0.49.0: a jaw and a chin on a narrower neck, vision/isolation_v049.md), so
# every person's box and anchors are new. Two rules with it, and one tried, from vision/flaws_v048.md:
#   R1 (templates.RAIN49, tried and left at "O"): `rain_coming` failed v0.48's gate at 0.889: of the three pictures one reader had "A back
#   garden under a grey sky with dark storm clouds." and the child "pointing up at the sky, perhaps at the storm clouds", and did not go on
#   to the rain. A watcher who looks up with a hand held out, palm up, for the first drop (the cast's `feel_rain`) read worse on the bench
#   than the pointer, so the pointer stays and the probes give it five pictures for three.
#   O5 (templates.ROPE49): the goat's rope half as thick again ("The goat's lead is thin and hard to see; it could be
#   read as a rope tying it to a stake, or just a stick/line on the grass.").
#   O6 (EDGE49): an animal's box ends at least 8 px above the picture's foot, where 4 px is the rule for everything ("The dog is cut off
#   at the bottom edge of the picture slightly; otherwise nothing looks strange."). The rule was written twice before it was this one.
#   First for every figure, people too, at 14 px: that took from the people the front strip of the ground, where a crowded picture stands
#   its largest figures, and tier 4 all but stopped placing (the set built under it needed 56 seeds for the tier-4 garden and a forced set
#   for the tier-3 playground, and found no tier-4 isomorph in 235 calls). Then for animals only, still at 14 px: the set came back to
#   v0.48's seeds in 14 cells of 16, and the tier-4 isomorph still would not build in 126 calls, because a stalking cat and a bird of
#   v0.48's own isomorph stand 8 and 10 px above the foot. At 8 px that isomorph builds on its seed, and of the 106 records built at
#   14 px two rebuild differently and were built again (a tier-2 cell and a probe). Each rule was tried with one call of last release's
#   isomorph, the switch on and off (TPDB_EDGE49, TPDB_EDGE49_PX).
# Revision 47 (v0.50): the grown figures are drawn anew (builder 0.50.0: marks of age and smaller heads, vision/isolation_v050.md), so their
# boxes and anchors are new. With it the work list of vision/flaws_v049.md, each rule behind a switch in templates.py and read on the bench
# against revision 46's drawing on the same seeds (vision/isolation_v050.md). Three rules stand and two were tried and left:
#   O2 (templates.SEAT50): "The girl looks small and perches a little above the plank; she might be slightly floating above the seat, but it
#   mostly reads as sitting." A child on the seesaw is set down until its own drawing rests on the plank: the rise is measured in the sprite
#   (`_under50`), where a constant of 14 units had been left 4 to 10 units too high by two redrawings of the bodies. The handle is a grab
#   bar that comes down to the plank ahead of the knees, since the seated riders hid the old post in their laps (draw.seesaw `arch`); an
#   empty seesaw has the same bars (settings.SEESAW50).
#   O2, the slider (templates.SLIDE50, tried and left at "O"): behind the chute's near wall, sunk until the wall hid the hips, or on top
#   of the far rail, the child sat "slightly above" the chute to as many readers as before. Where the slider is put is not what they see.
#   R1 (templates.LOST50 "M"): in the garden the lost balloon's string ends a head's height above the reaching hand, over the fence's
#   boards. WOOD45 had lifted it onto the hedge, up to 200 units from the hand ("may belong to the girl (she let go) or to someone else");
#   by the hand it was "still holding it" to two readers of three.
#   R2 (templates.HOSE50, tried and left at "O"): with no swelling before the paw no reader named a connector, and only one of three
#   went on to the stopped water, for two of three with it. The swelling stays.
#   O4 (templates.STAKE50): the goat's stake half as tall again, the rope in two turns round its upper part.
# None of the three that stand costs a place: each template alone placed on 12 seeds of 12 with its rule on and off (yield_set.py).
# 48 (v0.51): the list of vision/flaws_v050.md, each rule behind a switch whose "O" is revision 47's drawing (vision/isolation_v051.md).
#   R1 (templates.CATCH51 "C"): the thrown ball early on its path, a third of the way along it, at the end of a short dashed line from the
#   thrower's hand. At the far end of the arc, by a grown catcher's hands, it was hers to throw: "has just thrown a red ball (a dashed line
#   shows its arc) toward a girl" (v050 pic_79). Chosen on a bench in whole scenes: v0.50's two pictures of that pair built again from their
#   own records, three arms, four fresh readers an arm. Read the right way in 3 readings of 8 as screened, in 4 of 8 with the cast's new
#   poses alone, in 7 of 8 with the ball early. Three solid lines behind the ball ("B") were tried on cut-outs and left.
#   R2 (templates.BARROW51): no hose behind, under or beside the square-wheeled barrow or bicycle. The template is placed after every
#   template that lays a hose (planner.realize), and its box keeps off each hose's run, off the ground nobody may stand on and off the
#   garden's reel: "looks like a hose reel or a fan-like grate" (v050 pic_79), of the barrow's wheel with the sprinkler's hose behind it.
#   R4 (templates.PAW51, tried and left at "O"): the swelling ending short of the paw read as two pieces of hose.
#   R5 (templates.BREAD51): a slice of bread in the duck feeder's hand, and pieces in the air when the duck is far enough for an arc.
#   O1 (templates.LOST51): the lost balloon's string never ends on a rail of the garden's fence, by its gate, on a line of the backdrop or
#   over the pond: "although a viewer might wonder whether it is tied to something on the fence" (v050 pic_61).
#   O3 (templates.TIN51): the painter's tin at the heel.
#   O7: the stopped hose never under storm clouds (BlockedHose.sky), as the watering templates since revision 30.
# What the rules cost, each on twelve seeds with the switch off and on (tools/cycle/yield_set.py): the barrow alone 12 and 12 in every
# setting, with a sprinkler in the garden 12 and 11 and in the park 12 and 12, with the stopped hose and two events 11 and 11; the lost
# balloon 12 and 12 in the garden and the park and 10 and 10 in the playground; the bread and the tin 12 of 12.
# 49 (v0.53): the list of vision/flaws_v052.md (vision/isolation_v053.md).
#   R1 (draw.WHEEL53 "B"): the wheelbarrow's square wheel larger, 34 units from hub to side for 25, and the barrow raised with it.
#   `square_wheel` was under v0.52's gate: two readers of the four wheelbarrows did not notice the wheel ("Wheelbarrow, bottom right: grey.").
#   R2 (templates.JUMP53): no child jumping for joy beside a game of catch ("might be cheering, or jumping for the ball", a scorer's note).
# (The woman in purple was benched with it, specs.ANA53, and not drawn again: v0.53's cast is v0.52's, builder 0.52.0. This line said
# otherwise in v0.53's package, written before the bench and not put right.)
# v0.54: no new revision. The list of vision/flaws_v053.md was worked on one bench in whole pictures (vision/isolation_v054.md). Two drawings
# of the scene were read and not taken, the bicycle's square wheels larger (draw.WHEEL54) and tread on the barrow's square tyre
# (draw.TREAD54); both stay behind their switches and would act from templates.WHEEL54_REV. What was taken is in the cast (builder
# 0.54.0, castlib.actions.READ54): a grown man with facial hair reads with his head up. His sprite's box and mask are new in the
# reading poses, so a picture that holds one can place differently under the same rules.
# v0.55: no new revision. Sam's brief was the legs of a seated figure, and the work is in the cast (builder 0.55.0, castlib.people.SEAT55
# and castlib.actions.SIT55; vision/isolation_v055.md): in the seated postures the lower body is drawn in stiff pieces with a knee, the
# feet under the knees. A seated sprite's box and mask are new, so a picture that holds one can place differently under the same rules.
# 50 (v0.56): the list of the second part of vision/flaws_v055.md, a check of v0.55's 99 pictures by seven reviewers after its release
# (vision/isolation_v056.md, vision/design_tests_v056.md). Every rule and every drawing of the scene is behind a switch of its own, sw56(NAME)
# below ("O" is v0.55's; the name is given in brackets), and each was read blind before it went into scenes: the cast's drawings in pairs,
# the scene's in v0.55's own pictures built again (268 readings), the rules in nineteen new pictures (38 readings), and what that left
# open in a second round (50 readings).
# Placement:
#   P1 (BANK, PONDFIG): the pond has a sandy shore along its near side and darker water (draw.pond), and a person of another event stands
#   with at most 0.30 of its height above the pond's near edge. A doubt whether a figure stood in the water, at its edge or over it was
#   in 5 readings of 13 of v0.55's pictures, 4 of 28 with the shore alone and none of 10 in the new pictures.
#   P2 (EDGE): no figure's ground line lower than 970 (EDGE50_Y below, and why it is the ground line and not the box).
#   P3 (SUN): the street's sun 32 units lower, whole under the picture's top edge.
#   P4 (HOSEBED, HOSERUN): the sprinkler's hose crosses no flower bed, and no animal but the one that blocks a hose stands or lies on
#   a hose that runs (run_clear50).
#   P5 (LANE, FLOAT, REACH): a walker's lane reaches 70 units behind its line and 30 in front, and no filler stands in it; a duck keeps
#   120 units from an angler's float (FLOAT50_GAP; at 150 a duck and an angler shared a pond on 1 seed of 12); a child jumping for joy
#   is 150 units clear of the swing and the washing and is never in a picture with a held balloon, a lost one, a hat the wind took or
#   a floating box (templates._Ex56). The last two are the bench's own: beside the hat the jumper "jumps with both arms raised, as if
#   leaping to catch the hat", and under the box had "just tossed it".
#   P6 (PRAM): a pram's wheels on the path where the setting has one. (Lamp posts and bins at the path's edge: two hedged remarks in 297
#   readings, left.)
#   P8 (PICNIC): the blanket half as large again, the sitter and the basket in its middle. Off the blanket in 2 readings of 6 of v0.55's
#   pictures built again, in none of 4 on the larger one.
#   P9 (PHOTO): the photographer's subject 200 to 430 units away at the photographer's own depth and alone on that side, and the
#   photographer drawn from the side, the camera along the picture. With the first alone, at three-quarters, four readers of four still
#   asked what the camera was aimed at ("points out of the picture rather than at any particular person"); from the side all six
#   named the subject first, each with something else offered beside it.
#   P10 (BALLOONUP, DROPFRONT, DUCKNEAR): the playground's lost balloon has its string's end above the railing; a dropped ice cream lies
#   at least 120 units in front of the horizon; a lone duck swims at the pond's near side.
#   I9 (LADDER): the ladder that leans on nothing is 520 long and its top third stands against open sky, clear of hills, trees, clouds
#   and the sun, and its park has no lamp post (planner, the feature no_lamp: the one gap between lamp and tree was 111 wide). A support
#   behind it was offered in 4 readings of 9 of the short ladder and in neither of 2 of the long one.
#   I5 (RAINLINE): the garden's bird table is kept out of the line of the storm pointer's arm, as buildings and figures were.
#   I6 (HATHAND): the arm that reaches for the blown hat is clear of the garden's gate.
#   I10 (BOXHAND): no raised hand within 250 units of the floating box (templates.hand_clear56).
#   R3 (STEALAT), I1 (PARCEL): nobody's feet within 110 units of the thief bird's bench, and no thief bird in a garden whose hose reel
#   another template uses; the sprinkler's parcel on the path at its edge, and never with the garden's swing.
# Drawings of the scene taken: the bicycle with square wheels held by its owner, who is cast with everybody else (BIKE "H": the wheels
# named as wrong in the description or the inventory in 6 readings of 6, for 4 of 10 on its stand; leaning on a post, "L", in none of 8,
# and BIKEFALL "L" would let it lean when nobody is free); the wheelbarrow's square wheel at the round wheel's size and place, open on
# its spokes, the tub red (BARROW "C": 5 of 6, for 1 of 4 as v0.55 drew it and 2 of 8 as a solid square, "a black box at its front
# end"); the stopped hose with a nozzle twice the size, a drop at its mouth and water seeping at the reel, the swelling kept (HOSE "N",
# DRIP, SEEP: the dog as the one cause in 8 readings of 10, for none of 4; without the swelling, "B", 1 of 8; without the seep 3 of 8);
# the seesaw's ends on stops and the plain seesaw tilted 15 degrees (LOWEND, TILT); the thief bird half as large again, pulling the top
# slice off a larger sandwich (STEAL "B": no likelier to be read as stealing, 12 readings of 24 for 12 of 31, and no longer small);
# pink paint with a ribbed tray (PAINT, TRAY, ROLLER); a tray of seedlings (SEEDLING); bread thrown underarm (BREAD); the parcel with
# tape and a blank label (PARCEL); the kite tipped on a limb, yellow or orange (KITE: light in grey; the reading is as it was); the
# sprinkler's jets with a white core (SPRAY); a loose balloon that is never yellow (LOSTCOL); a stronger pink splat (SPLAT); wicker
# baskets (BASKET).
# Read and not taken (each "O" in SW56_DEFAULT): a long lead trailing on the step (LEAD: "a yellow garden hose" to 8 readers of 10, and
# in red to 2 of 10); the bird turned from the stalking cat (STALKBIRD: no difference); the rising water as streaks and drops (UPW: read
# as a spray, and missed once); the ball's trail only behind the ball (TRAIL: nobody had the ball on a string in either drawing, and
# who threw it was doubted in 6 readings of 8 for 1 of 4).
# The grey check (GREY "W", compose.grey_check): each record says whether every scored thing stands off in grey from what is round it;
# "B" would fail the layout. K1 (PRON): accepted phrases name a figure as she, he or they by the figure.
# What the rules cost, seeds placed of 12 with the band off (tpdb_work pricing, tools/cycle/yield_set.py): a pram alone in the park 7
# for 12, a photographer with two events 7 for 10 in the park, 8 for 11 in the playground, 9 for 10 in the street, the jumper with the
# washing 8 for 9, the ladder with an angler 13 of 24 for 10; every other rule the same count on and off. On v0.55's four tier-4 sets,
# six seeds each: park 4 and 4, street 5 and 5, playground 3 and 3, garden 5 and 4.
# revision 51 (v0.57): the list of v0.56's screen (vision/flaws_v056.md), each rule and each drawing of the scene behind a switch of its
# own (sw57, below: "O" is v0.56's), read blind in v0.56's own pictures built again and in new ones before it went into scenes (175
# readings in two rounds, vision/isolation_v057.md).
#   R1, the game of catch, which failed the gate at 0.833 on a drawing v0.56 had not changed ("it is going up and to the right, well
#   above the girl's hands ... or as a throw at the cat on the fence"). ARC: the flight bows 45 units over the straight line from the
#   hand to the hands, where it bowed 150 over the higher hand. CATCHLINE: the ball's disc 10 units clear of the fence's or railing's top
#   line, the whole flight under that line where the hand is under it, no dash along it, no cat on the fence within 150 units of the
#   flight, the ball's disc off the pond. No doubt of any kind in 0 readings of 6 of the old arc and 4 of 6 of the flat flight; no reading
#   of the flat flight, in 26, names the fence, a cat or the pond with the ball. CATCHCAST: the catcher is a child or a teenager and the
#   taller of the two throws: with the flat flight the ball stands halfway, and where a grown figure with raised hands caught, who threw
#   it was asked in 4 readings of 8, where a child caught in none of 8, and in 2 of 10 with the rule.
#   R2, the frying pan (0.900: "a watering can" first to two readers of five). The cast's pan is hollow, dark inside, on a wooden handle,
#   tipped (castlib TPDB_PAN57 "C"), and PANFLOW pours the water over its low rim as a sheet, the holder beside the bed and never in
#   front of it. A watering can first in 1 reading of 20, for 3 of 10 of v0.56's pan and 4 of 10 of the same pan with a pale inside;
#   but four readers of sixteen wrote it for every pan they were given. CANBY ("C"): an unused watering can stands on the grass behind
#   the holder and is a second cue of both contradiction items: a frying pan, plainly, in 20 readings of 20, each saying that the can
#   stands unused. (Revision 18 had taken the garden's own can out of every picture with the pan, when readers remarked on a can left
#   unused: that remark is the contradiction read, and this rule puts a can back on purpose, at the holder's feet.)
#   R3 and O4, the heavy seesaw (0.933). SEAT ("D"; castlib TPDB_SEAT57 must not be "O"): a yellow seat with a back at each end of the
#   plank, drawn where its rider sits, and rubber buffers fixed under the plank's ends in place of the blocks on the grass. The blocks
#   are no longer remarked on and the man is beside the seesaw or on the ground less often (5 readings of 10, then 3 and 1 of 10), but
#   where he sits is still doubted in 9 of 10 ("slightly in front of the yellow seat rather than squarely on it"): not settled.
#   HEAVY (castlib TPDB_HEAVY57): the man has no book; he sits with a hand on each knee and looks up at the child. With the book the
#   child was up because he reads (his weight given plainly in 1 reading of 10 on the new seat, 5 of 10 as v0.56 drew it); without it
#   in 6 of 10 and then 10 of 10. His item is "sitting on the low end of the seesaw, looking up at the child".
#   R5, the kite in the tree (caught, with "flying just in front of the tree" beside it in 8 readings of 8). KITESLACK: the string drops
#   from the reel to the grass, lies there in a curl and runs along the ground before it rises to the branch; the ground under it is
#   kept clear. Stuck with nothing beside it in 6 readings of 8. It costs the tier-4 park its seed.
#   O2 (PONDOWN): the bread thrower and the angler stand where at most 0.30 of their height is above the pond's near shore, as revision
#   50 has the figures of other events (over the rim or the edge in 7 readings of 8, then 1 of 8); crumbs lie only on the water.
#   O5 (WINDLINE): in a park the blown cap and the wind's lines are off the pond, with 70 units of open air ahead of the cap (the cap
#   "about to land in the pond" in 4 readings of 4, then none of 4); washing in a gust hangs straight from its pegs and curves out
#   toward its hem.
#   G1 (GREYCOL, GREYFAIL): a deeper pink for the paint, a darker box in the walker's way, a purple cap where the draw gave orange: the
#   five records that v0.56's grey check flagged pass it, and from this revision a layout that fails the check is refused.
# What the rules cost, seeds placed of 12 with the band off, on and off: the game of catch alone in the park 9 and 10, in a garden with a
# cat on the fence 10 and 11, in a park with two other events 4 and 6 (CATCHLINE); CATCHCAST places more often in three sets of five
# (12 for 10, 10 for 7, 10 for 7) and never in a playground with two other events that need a child; the blown cap in a park with two
# other events 10 or 11, 11 and 8 for 12, 12 and 10 (WINDLINE); every other rule the same count on and off, but KITESLACK on the tier-4
# park's own set, 0 of 12 for 2.
# Looked at and left: the other templates that the strict count marks down (the jumper, the begging dog, the walked dog, the fish in the
# tree, the walker about to trip), the grown figures called young first (counted by pose: it is the ice cream and the hose's nozzle as
# much as the drawing), the thief bird's size, the garden fence's rails behind the flat ball.
# revision 52 (v0.58): the list of v0.57's screen (vision/flaws_v057.md), each rule and each drawing of the scene behind a switch of its
# own (sw58, below: "O" is v0.57's), read blind in v0.57's own pictures built again before it went into scenes (248 readings in two
# rounds, a reader's pictures of a thing all of one arm: vision/isolation_v058.md).
#   R1, the wheelbarrow's square wheel (0.967; hedged in three of its five pictures). BARROW ("H"): a grown figure that no event has
#   cast wheels the barrow, a hand on each handle, the barrow's legs off the ground and the square wheel on the ground in front
#   (templates.SquareWheel._barrow58, draw.wheelbarrow_held58; the pose is the cast's walk_dog, whose fists are low and forward). As the
#   bicycle's owner does, the figure has an action, "pushing a wheelbarrow", in place of the entity "There is a wheelbarrow". The list
#   had asked for a wheel with a thicker rim: the rim was already the bicycle's (13 px each), and the two wheels that were drawn, "B"
#   with the bicycle's round hub and spokes at the old size and "C" the same at the bicycle's size, changed nothing: of ten readings an
#   arm the square wheel stood in no description, only in the unsure section ("- The wheelbarrow's wheel looks square rather than round,
#   which looks unintentionally odd."), and was not seen at all in 2 readings of 10 as v0.57 drew it, 4 with B and 2 with C. A parked
#   barrow is a prop ("- Red wheelbarrow (centre, front): parked, empty."). Wheeled, the square wheel is in the description or the
#   inventory in 9 readings of 16 (five readers of eight) for none of 16 parked, and unseen in none of 16 for 4 ("Its wheel is a square,
#   not a round wheel, so it could not roll properly."). Other readers read each arm, and the wheeled barrow also stands elsewhere in
#   its picture: the bench cannot part the two. B, C and "HC" (wheeled, with C's wheel; not benched) stay behind the switch.
#   R2, the kite in the tree (caught, with another reading beside it in three pictures of six). KITEREEL ("B"; castlib TPDB_REEL58 "B",
#   the pose kite_lost): the reel hangs in the child's lowered hand and the other arm is raised toward the kite, where the child held
#   the reel up before the chest as one does who is flying ("the boy holds the reel up as if still flying it"). Stuck with nothing
#   beside it in 24 readings of 34 over the two rounds, for 7 of 16 of the old pose; every one of the 34 says that the child holds the
#   reel or the string. "C", the reel lying on the grass at the child's feet: 30 of 34, but no reading says what the child holds, 22 of
#   24 remark on the spool on the ground, and three readers of eight doubt whose kite it is. Not taken: the gap to B is one reader's.
#   R3, the heavy seesaw. SEATFIT (with castlib TPDB_LOWSIT58 "B"): the man's thighs lie along his seat's pad with the shins upright
#   under the knees, and the pad runs on to 15 units short of his near foot (42 before). Off his seat or not surely seated in 6
#   readings of 15 of v0.57's drawing ("slightly in front of the yellow seat, on the beam, rather than squarely on it") and in 1 of 68
#   of the new one; kept up on purpose in 7 of 15 and then 5 of 68. The child is v0.57's: two new poses of her were read and lost
#   (castlib TPDB_STUCK58: both fists on the handle and leaning back, an ordinary game to four readers of eight and stuck in 1 reading
#   of 24, where v0.57's child with the new man is stuck or kept up in 20 of 24; bent forward and feeling for the ground, slipping off
#   her seat in 4 of 10).
#   O2, the plain seesaw. RIDE (castlib TPDB_RIDE58 "B", the pose seesaw_high): the child on the raised end sits on her pad with the
#   thighs along the falling plank, the shins hanging and both fists on the handle. Off or above her seat, floating or beside the
#   handle in 3 readings of 12 as v0.57 drew her and none of 8.
#   The fence's rails (the list's last line). CATCHRAIL: the thrown ball's disc keeps 10 units off the band of each rail of the
#   garden's fence and of the playground's railing where the rail runs (settings' new anchor fence_rails). The ball tied to the fence
#   in 3 readings of 9 ("at fence height") and none of 8.
# What the rules cost, seeds placed of 12 with the band off, on and off: CATCHRAIL 12 and 12 for the game alone in a garden, 11 and 12
# with a painter and a cat on the fence, 11 and 12 alone in a playground; BARROW "H" 12 and 12 alone in a garden or a park and with a
# swing and a painter, 6 and 11 in a garden beside a raker and a digger; KITEREEL the same count on and off but 9 for 8 in the tier-2
# park. And with the band, v0.57's tier-4 garden set of nine: 0 of 12 with the wheeled barrow for 5 parked. The cell now holds the man
# who sits on nothing in the barrow's place (tools/cycle/forced_cell.py, "v058garden").
# Looked at and left: the other templates that the strict count marks down (the lost balloon, the stalking cat, the floating box, whose
# tilt and missing ground shadow are benches already run, the windy hat, the upward water, the dog at the door); the grown figures
# called young first (the scorers now write the word into a field of its own); the seep at the hose's reel; the fence's foot line,
# which the ball lies across a little more often now that it keeps off the rails.
# revision 53 (v0.59): the list of v0.58's screen (vision/flaws_v058.md), each rule and each drawing of the scene behind a switch of its
# own (sw59, below: "O" is v0.58's), the drawings read blind in v0.58's own pictures built again before they went into scenes (144
# readings in one round, a reader's pictures of a thing all of one arm: vision/isolation_v059.md).
#   R1, the heavy seesaw's child (0.967; not said to be stuck in two pictures of five). The cast's, not the scene's: castlib
#   TPDB_STUCK59 "B", the pose seesaw_stuck_call. She leans to the man over the handle and holds both arms out to him, hands open, the
#   mouth wider. Stuck or kept up in 17 readings of 18 and to six readers of six ("Because he is heavier, she is stuck up high."), for
#   11 of 18 and four of six with v0.58's child ("Nothing looks wrong; the seesaw tilts the way you would expect."). The scene asks
#   for the same pose and expression, and the item's text is unchanged.
#   R2, the floating box (1.00, with "floating/falling" in the description itself in two pictures of five). BOX ("B"): the box is
#   level and a small bird is at rest on its top (templates.FloatingBox.place, draw.box_bird59; the bird is part of the box's element
#   and no item). The list had asked for the level box alone: that was BOX41 "L" (v0.41), still falling or thrown to two readers of
#   three. A bird perches on what keeps still. A falling, thrown or flying reading beside the floating one in 22 readings of 22 of the
#   tilted box (in the description itself in 15), in 18 of 18 with the bird on the tilted box ("C": "It could be falling, or just
#   floating.") and in 2 of 18 with the bird on the level box, neither in the description. What the level box brings back is v0.13's
#   worry, in the unsure section of 11 readings of 18 and answered there ("It might be read as far away on the trees, but it is drawn
#   against the sky."). Rules that go with it: in a park the level box hangs clear above the hills and the far trees; in a street the
#   box keeps its tilt (no open sky; a level box before a shop front could be fixed to it); the bird looks the other way when the sun
#   or a cloud would touch it, and the place is refused when both ways touch; the box's own rules are asked of the box with its bird.
#   "D" (level, no bird) and "C" stay behind the switch.
#   R3, the two owners (the barrow's pusher of v0.58 and the bicycle's owner of v0.56). The list had them placed without a figure's
#   rules; they were not (scene.fits reads the figure from its box: the shore rule of revision 50 was asked of the pusher 165 times
#   while one picture was built). OWNER ("B"): what was missing. The owner's own ground point is walkable and passes feet_free, and
#   the owner's box and the wheeled thing's box keep 14 units off a flown kite's string AS DRAWN (templates.SquareWheel._owner_ok59,
#   _kite_string59): fits tests the straight line between the string's ends (revision 9) and FlyKite draws a curve up to 36 units off
#   it. In the park where a reader remarked on the string behind the pusher's head the line was 23 units from her box and the curve 1.
#   Ten of v0.58's eleven pictures with a square wheel are the same to the pixel; that park moves on its own seed. No seed lost in nine
#   sets of twelve. "G" (the ground part alone) and "S" (the string part alone) stay behind the switch. Not done: the same gap between
#   line and curve holds for every figure placed after a flown kite.
#   The fence's foot line (the last section of the list). CATCHFOOT ("B"): the thrown ball's disc keeps templates.CATCHRAIL58_GAP (10)
#   off the line where the garden's fence and the playground's railing meet the grass (settings anchor fence_foot;
#   templates.PlayCatch._foot_clear59), as revision 52 keeps it off the rails. v0.58's six pictures of the game are the same to the
#   pixel; seeds of twelve 12 and 12 in a garden, 11 and 11 with a painter and a cat on the fence, 12 and 12 in a playground.
#   A forced set that stopped the build (the same section): no switch. The planner takes the hose reel out of a garden that holds
#   pan_watering (revision 17), water_flowers, water_upward or sprinkler_package (revision 19); BlockedHose.place and HoseWater.place
#   read the reel's anchor in their first line and now refuse the place when it is not there. The new line runs only where the old
#   code raised KeyError and left no record.
#   Read or priced and NOT taken (named in SW59_DEFAULT with "O"). SPRAY: the sprinkler's longest arc on the parcel's lid and the middle
#   one on its near side (O5). A doubt that the water reaches the parcel in none of 18 fresh readings of v0.58's drawing and in 2 of
#   18 of the new one, both one reader's; the screen's remark was one reader's habit. WINDCLEAR: no empty swing and no washing in the
#   blown cap's way (O3). It moves one of v0.58's five pictures, costs another its seed and a garden one seed of twelve, and cannot
#   reach the remark it was written for: the wind is drawn across the whole picture on purpose (revisions 11 and 12).
# revision 54 (v0.60): the list of v0.59's screen (vision/flaws_v059.md). Each drawing of the scene sits behind a switch of its own
# (sw60, below: "O" is v0.59's), and was read blind in v0.59's own pictures, built again, before it went into scenes (144 readings in
# one round; a reader sees a thing in one drawing only: vision/isolation_v060.md).
#   Two changes belong to the scene and the planner:
#   SEEP ("C"), the stopped hose. v0.56 drew drips and a small puddle at the hose's reel to show that the water is on. All 12 readings of
#   that drawing see the drips, and 8 of the 12 use the word leak, 6 of them only as a possibility. It stood beside the dog as a second fault. Now there is a tap with a red
#   handle on the house wall and a short hose from it to the reel (draw.py, beside tap_seep). The dog is said
#   plainly to stop the water, with the word leak nowhere, in 10 readings of 12 ("O" 2, "B", a pool under the nozzle, 7). Without the
#   test for a leak it is 9 ("O"), 9 ("B") and 10 ("C"), so the gain is the missing leak. "B" stays behind the switch.
#   What "C" costs: the tap stands close to the corner of the wall. Two bench readings of 12 and four screen readings of five find its place odd.
#   Forced sets (planner.choose): two templates of a forced set that claim the same thing are refused at once, where the planner used to
#   try fourteen layouts a seed before it failed. No switch: the test runs from revision 54, and a set it refuses could never be built.
#   Three changes belong to the cast (castlib), each a pose or a face drawn again:
#   TPDB_SCARED60 "B", the child stuck on the heavy seesaw: v0.59's pose with a frightened face. A happy word for her in 1 reading of 12
#   (O: 8), a fear word without a hedge in 9 (O: none). She still holds nothing.
#   TPDB_JUMP60 "C", the jump for joy: a wide star, both arms and both legs spread. The jump stands alone, with no other reading beside
#   it, in 8 readings of 12 (O: 1). What it costs: the child hangs higher above its shadow. Nobody on the bench calls that floating; in
#   the screen two readings of five say that floating is possible and a third says "floating a little".
#   TPDB_STALK60 "B", the stalking cat: a lower creep, the head level with the back. A stalking word with no hedge in 12 readings of 18
#   (O: 7); any doubt of what the cat does in 3 (O: 8).
#   Written and NOT taken (named in SW60_DEFAULT with "O"). ONEBIRD: no floating box in a picture that holds a perched, a thief or a
#   stalked bird. No reader has been confused, and it cuts the plans that hold the box from 51 to 20 of 1,200. Looked at and left: the
#   kite's string for every figure (no figure of any record stands within 14 units of it; the closest is 40) and the wind.
# revision 55 (v0.61): the list of v0.60's screen (vision/flaws_v060.md). Each drawing of the scene sits behind a switch of its own
# (sw61, below: "O" is v0.60's), and was read blind in v0.60's own pictures, built again, before it went into scenes (192 readings by 24
# readers in one round, 16 by 8 in a second: vision/isolation_v061.md). "old" is v0.60's drawing, read by v0.60's screen and by the bench.
#   SWING "B": the child swings toward us, level on the seat (templates.Swing.forward61). Read as swinging sideways by 9 of 12 readers of the
#   old drawing, and by 1 of 8 (with a doubt) of the new. "C", the whole swing from its side: 6 of 8 found its frame odd.
#   SWINGFRAME "B": the playground's frame is as wide as its one swing. HANDLE2 "C": the seesaw has a handle for each rider, in grey.
#   SLIDEFOOT "C": the chute reaches the grass and shows its floor, and a child on it sits inside.
#   TAP "B": the tap stands on a plate on the wall, farther from the corner, and the stopped hose bulges round. Its place was odd to 8 of 16
#   readers, then to 1 of 12; the bulge was doubted by 11 of 16, then by 1 of 12. In a garden with the hose reel the door moves 55 left.
#   THIEF "D": the thief bird at 1.15 for 1.5, the sandwich at 0.8 for 1.3, five crumbs. "B" (0.9, 0.9) ended "bird too big" (11 of 16 to 0 of
#   12) and cost the theft (5 of 12 read "only about to"); with "D" 16 of 16 readings have the bird at the bread and 1 calls it large.
#   DOORBENCH "B": the garden bench stands on the lawn and not at the door (not in tier 4, where the lawn is full). GLASS: grey window panes under a dark sky. PEG: bigger pegs and
#   plain drops. PRAMAXLE, SHADE: a strut to each wheel of the pram, shadows for the pram and the watering can. BARROWSHADE: the barrow's
#   shadow under its wheel. BLANKET: the pattern ends at the blanket's edge. HATFIT: a grown woman loses a straw hat, not a cap. HOLE: a hole
#   half as wide and deep again. WAKE "B": a duck's ripples stay on the water.
#   Not taken: JUMPLOW (the shadow nearer the jumping child: "dancing" in 7 of 12 readings for 2 of 12) and POINTBALL (the arm in line with
#   the stuck ball: the ball named first in 5 of 12 descriptions for 6 of 12, and it costs places).
# revision 56 (v0.62): the list of v0.61's screen (vision/flaws_v061.md), each drawing behind a switch of its own (sw62, below). Counts are of
# readings in v0.62's blind tests (vision/isolation_v062.md), old drawing then new.
#   TAPALL "C": no hose reel where nobody uses the hose; where somebody waters, a tap on the wall feeds the reel. "No tap": 5 of 8, then 0 of 8.
#   "B" (a tap and a reel in every garden) had 0 of 8 too, but other small doubts in 7 of 8 readings for C's 3.
#   JUMPLINE "C": three short lines under the jumping child's feet. Floating offered by 2 of 8, then 0 of 8; the lines read as motion 8 of 8.
#   "B" (the child nearer the ground): floating 0 of 8, but another idea in 4 of 8 (2 of 8 before, 1 of 8 with the lines).
#   HEADEDGE "B": a figure whose head lies over the front edge of the pond is moved, by 70 at most. Overlap named in 6 of 12, then 1 of 12.
#   TWOBIRDS "B": two birds at one person's feet have one size (different in 4 of 4, then 0 of 4).
#   BOUGH "B": a branch starts behind a clump of leaves; no pale clumps. Tree called odd in 5 of 12, then 2 of 12 (or remarked on: 6, then 7).
#   GROUND "B": a sweeper stands on paving and a raker on grass, if there is room (ground odd in v0.61's screen 4 of 5; in the test 0 of 5 both ways).
#   FENCETOP "B": the fence is level, with a rail, when an animal stands on it (odd in 2 of 4, then 0 of 4).
#   ROLLER "B": the board is painted up to the middle of the roller's sleeve (order of the boards remarked on in 2 of 3, then 1 of 3).
#   DOGSIZE "B": the sleeping dog a third larger, and drawn again (cast, SLEEP62). BABY "B": the baby has the skin colour of who pushes it.
#   LEAN "B": the held balloons stand more upright. WINDBEND "B": the flowers bend with the wind that takes a hat. BUSHPOND "B": the left bush of
#   the park is smaller and clear of the pond. With it, whoever sits on air keeps off the flower bed (one sitter had moved against it).
#   Not taken: HANDLE with the cast's GRIP62 (the man's fists on his seesaw handle: the girl is said to be stuck in 5 of 8 readings for 7 of
#   8, and ordinary play is offered in 4 and 5 of 8 for 2 of 8; ASTRIDE62 was on in both), ASTRIDE62 (her legs), SLIDEIN (the child deeper in the slide) and CANARM (the
#   watering can over the arm): no gain.
# revision 57 (v0.63): the list of v0.62's screen (vision/flaws_v062.md), each drawing behind a switch of its own (sw63, below). Counts are of
# readings in v0.63's blind test (vision/isolation_v063.md): fresh readers of the old drawing, then of the new (and v0.62's screen, S, where said).
#   HANDLE "B" with the cast's GRIP63 "B": the man's fists on his seesaw handle, the girl as v0.62 drew her. His hands on the handle 1 of 8,
#   then 6 of 8; the girl said to be stuck without a hedge 1 of 8, then 5 of 8; another idea 5 of 8 in both. "C" (no handle at his end, his
#   hands as before): hands on his knees 3 of 8, stuck without a hedge 4 of 8.
#   POND "B": a figure whose body touches the pond's front edge is moved (body_edge63, moves63). Five of v0.62's pictures change; eight cannot,
#   where a grown figure is taller than the ground in front of the pond. Overlap S 1 of 4; 0 of 12 both ways.
#   PILE63 "B": the swept heap further ahead of the broom, clear of the sweeper's feet. A foot hidden S 6 of 8; 0 of 12 both ways; the
#   sweeping plain 12 of 12, then 11 of 12.
#   PEG63 (no peg where nothing hangs), TROUSERS63 (trousers hang level), CANROSE (a rose on the idle can), BEGNOSE (the begging dog clear of
#   the bench), DOOR63 (a larger door), BUSHWALL (the left bush clear of the house; a bush with no room is left out), FENCECAT (the cat on the
#   fence walks away from the tree), TRUNK (a trunk's foot flares into the grass), RUNGS (rungs behind the ladder's rails), BLANKET (the
#   blanket less slanted), all "B": each was named in v0.62's screen and by no fresh reader of either drawing; none adds a doubt.
#   Not taken: BOUGH (dark leaf edges only over the branch: a flat stick, shelf or pasted-on branch 0 of 12, then 4 of 12), WINDTREE (the trees
#   lean with the wind: seen by no reader; nothing else moves 1 of 6, then 4 of 6), SEEDS (seeds fall straight down: a stylised straight
#   line 0 of 7, then 3 of 7), BOXLID (a lid band on the floating box: named by no reader; birdhouse ideas 4, then 7 of 12) and ROLLER63
#   (the painter nearer the fence: it gains 10 to 25 px only; not tested).
# revision 58 (v0.64): the list of v0.63's screen (vision/flaws_v063.md), each drawing behind a switch of its own (sw64, below). Counts are of
# readings in v0.64's blind test (vision/isolation_v064.md): fresh readers of the old drawing, then of the new (and v0.63's screen, S, where said).
#   LINECLEAR "B": the washing line's posts meet the grass higher up, behind whoever hangs the washing; a raker goes near a post only if she
#   has no other place, and a game of catch keeps its players and its ball off the posts. Who or what is in front of a post or of the line
#   called odd or unclear: S 4 of 6; 4 of 12, then 0 of 12.
#   HOSELEG "B": the blocked hose rises to the hand clear of its holder's legs. "In front of or behind" the leg hard to tell, in the two
#   pictures it was said of: S 2 of 2; 1 of 6, then 0 of 6 (one reader of the new: the hose's path "a bit odd ... it looks fine").
#   POTS "B": the garden's two flower pots at the fence's foot. Said to be by or against the fence 4 of 10, then 8 of 10; called odd in
#   place S 1 of 5; 0 of 10 both ways. Where the fence's foot is taken they are left out (one picture of the test).
#   A filler keeps its gap from an event's prop (the painter's tin, a dug hole) as it does from a scored thing: not in the test; seen when
#   v0.63's pictures were carried over, where the pots at the fence's foot stood behind the tin with its handle over a pot (one probe).
#   Not taken: SITAIR with the cast's SITAIR64 (the figure who sits on nothing leans back with the legs stretched out: a squat offered 5 of
#   12, then 0 of 12, but sitting on the ground 1 of 12, then 8 of 12, twice as plain fact, and one reader found no missing seat).
#   TINSIDE (the painter's tin moves to another of its places when a figure placed before the painter stands against it: it does not mend
#   the picture it was named in, v0.63's 4, where the figure was placed after; it moves the tin of one other picture, which no reader of
#   either drawing remarked on, 2 readings each).
#   The cast's WALK64 (the rear shoe ahead of its leg; "C" the leading sole flatter too) and LIP64 (the mouth lower under the moustache)
#   are not taken either: see castlib/actions.py and castlib/face.py. v0.64's cast is v0.63's.
# revision 59 (v0.65): the list of v0.64's screen (vision/flaws_v064.md), each drawing behind a switch of its own (sw65, below), tested as
#   whole pictures by 24 blind readers of 8 (vision/isolation_v065.md). Counts: S is v0.64's screen; then the fresh readers of the old
#   drawing; then those of the new.
#   POTLINE "B": the garden's rear flower pot stood 20 above the front one, its rim at the fence's lower rail and its leaves over it, and
#   was read as standing on the rail; both pots' feet are on one line now (POTS64_Y). An odd place or height offered (on the rail,
#   hovering, not on the ground): S 4 of 6; 2 of 12, then 0 of 12. Two heights noticed: S 5 of 6; 2 of 12, then 0 of 12.
#   SEESAWSEAT "B": the seesaw that nobody rides gets the ridden seesaw's yellow seats (it was a bare plank with two handles: "only handles,
#   no seats drawn", S 1 of 1). No fresh reader called a part missing (0 of 12 both ways). Seats named 0 of 12, then 4 of 12; handles
#   named 4, then 11; no part named 3, then 0; nothing about the parts called odd in either.
#   PRAMPATH "C": a pram and its pusher stand on one surface: from the rear heel to the front wheel's rim all on the path (PRAM65_IN
#   inside it), or nothing of them within PRAM65_GAP of it (in the park that is the grass: its path is never wide enough for both). The
#   old rule is the last try, so that no picture is lost. Their place off the path raised: S 2 of 2; 8 of 12, then 4 of 12; with the
#   word odd, unusual or unclear 3, then 0; the pram at or over the path's edge 7, then 0.
#   Not taken: PLANTCUE (an empty pot on its side by the kneeling planter: planting read with no other idea 20 of 24, then 14 of 24;
#   pulling up or weeding offered as well 4, then 6; how the pot came to lie there left open in 19 of 24). GOATROPE (the goat's rope
#   leaves the collar's lower end, hangs clear of the legs and runs on the grass to the knot: the rope called odd 1 of 12, then 6 of 12;
#   a rope "lying on the ground" or "trailing", not tied, offered 0, then 3). RUNBENCH and POINTLAMP (a rule for one picture each, not
#   tested: the first deals its picture anew, the second leaves 3 of 12 park layouts).
#   The cast's ROD65 (the rod's butt ends at the rear fist) and ROLLER65 (the roller's frame in the pole's colour) are not taken either:
#   see castlib/actions.py. v0.65's cast is v0.63's.
# revision 60 (v0.66): the list of v0.65's screen (vision/flaws_v065.md), each drawing behind a switch of its own (sw66, below), tested as
#   whole pictures by 24 blind readers of 8 (vision/isolation_v066.md). Counts: S is v0.65's screen; then the fresh readers of the old
#   drawing; then those of the new.
#   LAMPSKY "B": the park's lamp post stood on the pointing line of the worker who points at the storm clouds ("or at the lamppost top",
#   S 1 of 1). When its head is within LAMP66_DEG degrees of that line it is moved beyond the pond's far end (settings.LAMP66_SPOTS).
#   The lamp post offered as what is pointed at: 15 of 24, then 4 of 24 (8 of 12 readers, then 3). Rain said to be coming in 24 of 24
#   both ways. The lamp post called odd ("very tall", both of one picture): 0, then 2.
#   BARROWPUSH "B": the wheelbarrow's pusher leans BARROW66_LEAN degrees into the barrow. A small gain that did not hold in v0.66's screen (vision/flaws_v066.md): pulling as the main reading S 1
#   of 3; 2 of 24, then 0 of 24 (all of v0.65's picture 42, where he goes right). With a doubt in the unsure section counted too
#   (pulling, dragging or facing away offered) it is 2 of 24 both ways; on the six pictures where he goes right 2 of 18, then 1 of 18.
#   The posture called odd 0 both ways; pushing with no other idea 21 of 24, then 22.
#   PRAMLAST "B": PRAMPATH's last try (revision 50's rule) is no longer made: a pram and its pusher are on the path or clear of it, or
#   the layout is given up. Not tested as a row: the one picture that the last try drew (v0.65's 56: "The pushchair has left the path",
#   S 1 of 1) can no longer be built, and another probe takes its place.
#   Not taken: RUNBENCH (v0.65's rule with RUNBENCH66_MORE more spots: the runner tied to the bench S 1 of 1; 7 of 24, then 0 of 24; but
#   another thing said to stand oddly or in the runner's way 0, then 7, and the runner said to run into a flower bed 0, then 5: in the
#   four new pairs the rule found no place for him and the picture was planned anew. A runner in the foreground drew no jump, leap or
#   hover, 0 of 19 readings, for 12 of 24 where he stands farther back: a lead, as the pictures differ in more; the next thing to try is his depth, not the bench). PANPOUR
#   (the pan's sheet of water narrower toward its end: the water called odd S 1 of 5; 10 of 24, then 14 of 24). SWINGFWD (a swing's
#   seat drawn forward and low: it reads as a seat that hangs low on long ropes; left by the worker who drew it, not tested).
#   v0.66 has no cast switch and changes no figure: its cast is v0.63's.
# revision 61 (v0.67): the list of v0.66's screen (vision/flaws_v066.md), each drawing behind a switch of its own (sw67, below), tested as
#   whole pictures by 24 blind readers of 8 (vision/isolation_v067.md). Counts: the fresh readers of the drawing as v0.66 had it (24
#   readings by 12 readers), then those of the new one (24 by 12 others).
#   RUNNEAR "B": a runner is set down in the foreground with his way clear (templates.Run.place; the rule and its three tries are
#   written at templates.RUNNEAR67_Y). The runner tied to the bench (a leap over it, his feet or his shadow at its top, his place behind
#   it called unclear): 4 of 24, then 1 of 24, which is the least fall that the test's rule takes, and it rests on how two hedged lines
#   are sorted (vision/isolation_v067.md). Beside it: a jump or a leap offered at all 5, then 0; off the ground, lifted or floating 10,
#   then 2; running with no other idea 11, then 19. Run into, through or over a thing 0 both ways. Another figure or thing said to
#   stand oddly 2, then 4 (the feeder before the pond, the lamp post: the rule moves neither).
#   The rule changes none of v0.66's pictures: its picture 69, whose remark opened the row, is drawn by the rule's last try, which is
#   v0.66's own place for him. Of 35 park seeds on which he stood above the bench, the feeder placed before him, the rule brought him
#   forward on 6.
#   Not taken: BARROWPOSE (a pushing pose of its own for whoever wheels the barrow; the cast's TPDB_PUSH67. With v0.66's drawing none
#   of 24 readings of six new pictures had the figure pull the barrow or face away from it, so the test could show no repair; the new
#   pose drew the one push-or-pull doubt and two remarks on stretched handles). TREEHOLD (the ball or the fish in an opening of the
#   leaves and no branch: the branch called odd 12 of 24, then 0; but the opening called a cut-out, or given a second reading as a hole,
#   a nest or a picture, 0, then 14). SWINGSIDE (the swing seen from its side, the child swung out: a doubt whether the swing moves 8
#   of 24, then 0; but the frame called odd or incomplete 0, then 23, and its single rope 0, then 23).
#   v0.67 changes no figure: its cast is v0.63's.
# revision 62 (v0.68): the list of v0.67's screen (vision/flaws_v067.md), each drawing behind a switch of its own (sw68, below), tested as
#   whole pictures by 36 blind readers, one picture of a row each, 18 readings an arm and row (vision/isolation_v068.md). Counts: the fresh
#   readers of the drawing as v0.67 had it, then those of the new one.
#   No drawing of the scene was taken, so revision 62 places as revision 61 does. The one drawing taken is the cast's: TPDB_WAVE68 "B", the
#   wave's open hand (the raised hand read with another act, hailing, signalling, reaching or a fist: 12 of 18, then 2; counted broadly, with
#   "trying to get attention", 14, then 10; nothing about the hand or the arm called odd either way).
#   Not taken: SLIDESEAT (the child's seat and shoes on the chute: the child said to hover over it 4, then 2, a fall of two). TREELEAF "C"
#   (leaves over the thing's lower part, no branch: the branch called a shelf, sticking out or pasted on 9, then 3; but the ball offered as
#   an umbrella, the fish as a leaf or a bird, the thing partly hidden, the bird perched or flying off: 0, then 9). KITELOOP (the string with
#   no loop: its slack on the grass called odd 5, then 8, and its straight rise to the kite 1, then 10). SWINGOUT (the frame turned three
#   quarters, the child swung out: a doubt that the swing moves 10, then 0; but the child at or through the frame's leg 0, then 17, and the
#   swing going sideways 0, then 14; "C", the shadow alone taken away, was not tested). The cast's TPDB_DUCKLOOK68 (tipped 1, then 4: not
#   shown) stays "O"; templates.DUCKFIT68, the bread's arc for that duck, acts on its pose only and so changes nothing with the release's.
#   v0.67's seesaw pictures were read again (the girl stuck up high 14 of 15): they stand.
# revision 63 (v0.69): the list of v0.68's screen (vision/flaws_v068.md), each placing behind a switch of its own (sw69, below), tested as
#   whole pictures by 18 blind readers, five pictures each, 18 readings an arm and row (vision/isolation_v069.md). Counts: the fresh readers
#   of the placing as v0.68 had it, then those of the new one.
#   Nothing was taken, so revision 63 places as revision 62 does, and the cast is v0.68's.
#   Not taken: RUNLAST (templates.py, above _run_stays67: the runner's last try off the bench's line; R1). The runner read with a bench idea
#   (a leap, a run into it, or only heading for it) 4 of 18, then 3 in "B" (the first spot off the bench's line, the plan kept) and 4 in "C"
#   (the layout given up); harm in both: a rock behind him, his face or pose, his place against the pond's edge (2, then 6 and 8).
#   PONDEND (body_edge63 and heads_off62, POND69_SIDE: a standing figure at the pond's depth set clear of its outline and off the lamp post;
#   R5): at the rim, very close or the feet unclear 1 of 18 (not shown), then 5; very close to the post, contact denied, 2, then 9.
# revision 64 (v0.70): the list of v0.69's screen (vision/flaws_v069.md), each drawing behind a switch of its own (sw70, below), tested as
#   whole pictures by 18 blind readers, four pictures each, 18 readings an arm and row (vision/isolation_v070.md). Counts: the fresh readers
#   of the drawing as v0.69 had it, then those of the new one.
#   Taken: SWINGSHADE (templates.py, Swing.place: no shadow under a swing that swings; R4). The shadow called odd (to one side of the seat,
#   or in front of the frame) 4 of 18, in three pictures, then 0; harm 1 (the ropes "hard to see"). Beside the rule, as set down before: the movement doubted
#   14, then 14; the ropes said to hang straight 12, then 7; the lines under the seat read as something else 3, then 6.
#   Not taken: TREEFORK (templates.py, _fork70 and _fork70_tip: the branch under a ball or fish in a tree forks; R5). The branch called a
#   shelf, a ledge, sticking out or pasted on 10 of 18, then 8; the fish called a toy or ornament 5 of 9, then 8. The ball said stuck or
#   caught "in the branches" 1, then 8 (a loose count; caught in a fork or between branches, as set down before, 0, then 1).
#   So revision 64 places as revision 63 does, and draws a swing that swings with no shadow.
# revision 65 (v0.71): every row of v0.70's list (vision/flaws_v070.md) says leave, so no drawing and no placing was tested. Revision 65
#   places and draws as revision 64 does; v0.70's switches (sw70) act from revision 64 on, so they are the same here. v0.70's set and probes
#   were built again under it, and the sixty-eighth blind screen reads them with another deal (tools/cycle/make_readers.py --spread --seed 71).
# revision 66 (v0.72): every row of v0.71's list (vision/flaws_v071.md) says leave, and none has a new idea, so no drawing and no placing
#   was tested. Revision 66 places and draws as revision 65 does. v0.71's set and probes were built again under it, and new probes
#   (tools/cycle/probes.py 5, from seed 72001) put every event type in at least five pictures of the sixty-ninth blind screen.
# revision 67 (v0.73): every row of v0.72's list (vision/flaws_v072.md) says leave, so no drawing and no placing was tested. Revision 67
#   places and draws as revision 66 does. v0.72's set and probes were built again under it, and the seventieth blind screen read the same
#   149 pictures again with another deal, the second test that v0.72's list asks for.
# revision 68 (v0.74): every row of v0.73's list (vision/flaws_v073.md) says leave, so no drawing and no placing was tested. Revision 68
#   places and draws as revision 67 does. v0.73's set and probes were built again under it, and the seventy-first blind screen read the
#   same 149 pictures a third time with another deal, to see whether the pointer's 4 of 5 holds (v0.73's list, R10).
# revision 69 (v0.75): the list of v0.74's screen (vision/flaws_v074.md), its first row (the man in red who waves, in 103, called a woman in
#   every screen since v0.63, or a person) tried at Sam's word, its placing behind a switch of its own (sw75, below), tested as whole pictures by 12 blind
#   readers, three pictures each, 18 readings an arm: 103 and five new garden pictures (vision/isolation_v075.md). Counts: the fresh readers
#   of the placing as v0.74 had it, then those of the new one.
#   Taken: SEAM (Scene.gap_hang75 and Scene.seams75: a person of HEAD62_EVENTS on the garden's lawn whose outline hides the top end of a gap
#   of the fence and lets it out first between eye level and the chest is moved side to side, the shortest way and at most 40 units, until
#   no gap hangs from the head; R1). The man called a woman, or his hair tied back, 7 of 18, in four of the six pictures, then 0; whom he
#   waves at unclear 17, then 18; his place against the fence or a pole remarked on 2, then 7 (four of the seven taken back in the same
#   sentence). Of the release's 149 pictures it moves only 103's waver (10 units). The cast is v0.74's.
# revision 70 (v0.76): every row of v0.75's list (vision/flaws_v075.md) says leave or watch; two say to watch the next test (R1, the man in red
#   who waves in 103, moved by SEAM in revision 69; R5, the slide in 122, given two readings once). Revision 70 places and draws as revision
#   69 does. v0.75's set and probes were built again under it, and the seventy-third blind screen read the same 149 pictures again with
#   another deal.
# revision 71 (v0.77): every row of v0.76's list (vision/flaws_v076.md) says leave but one, which says to watch the next test (R15, the
#   bird by 115's sandwich, given a half mark once). Revision 71 places and draws as revision 70 does. v0.76's set and probes were built again
#   under it, and the seventy-fourth blind screen read the same 149 pictures again with another deal.
# revision 72 (v0.78): every row of v0.77's list (vision/flaws_v077.md) says leave. Revision 72 places and draws as revision 71 does.
#   v0.77's set was built again under it, the probes were built afresh on seeds no earlier probe used (from 78001), and the
#   seventy-fifth blind screen read the set again with pictures that no reader had seen.
# revision 73 (v0.79): every row of v0.78's list (vision/flaws_v078.md) says leave but the swing's, which asks to be read on a second
#   set of new pictures. Revision 73 places and draws as revision 72 does. v0.78's set was built again under it, the probes were built
#   afresh on seeds no earlier probe used (from 84001), and the seventy-sixth blind screen read the set again with pictures that no
#   reader had seen.
# revision 74 (v0.80): every row of v0.79's list (vision/flaws_v079.md) says leave. Revision 74 places and draws as revision 73 does.
#   v0.79's set was built again under it, the probes were built afresh on seeds no earlier probe used (from 90001), and the
#   seventy-seventh blind screen read the set again with pictures that no reader had seen.
# revision 75 (v0.81): every row of v0.80's list (vision/flaws_v080.md) says leave. Revision 75 places and draws as revision 74 does.
#   v0.80's set was built again under it, the probes were built afresh on seeds no earlier probe used (from 96001), and the
#   seventy-eighth blind screen read the set again with pictures that no reader had seen.
# revision 76 (v0.82): every row of v0.81's list (vision/flaws_v081.md) says leave. Revision 76 places and draws as revision 75 does.
#   v0.81's set was built again under it, the probes were built afresh on seeds no earlier probe used (from 102001), and the
#   seventy-ninth blind screen read the set again with pictures that no reader had seen.
# revision 77 (v0.83): v0.82's list (vision/flaws_v082.md) asks for no drawing until its two yardsticks are counted again. Revision 77
#   places and draws as revision 76 does. v0.82's set was built again under it, the probes were built afresh on seeds no earlier probe
#   used (from 108001), and the eightieth blind screen read the set again with pictures that no reader had seen.
# revision 78 (v0.84): v0.83's list (vision/flaws_v083.md) meets neither of its two yardsticks, so nothing is drawn. Revision 78
#   places and draws as revision 77 does. v0.83's set was built again under it, the probes were built afresh on seeds no earlier probe
#   used (from 114001), and the eighty-first blind screen read the set again with pictures that no reader had seen.
# revision 79 (v0.85): v0.84's list (vision/flaws_v084.md) meets neither of its two yardsticks, so nothing is drawn. Revision 79
#   places and draws as revision 78 does. v0.84's set was built again under it, the probes were built afresh on seeds no earlier probe
#   used (from 120001), and the eighty-second blind screen read the set again with pictures that no reader had seen.
# revision 80 (v0.86): v0.85's list (vision/flaws_v085.md) meets neither of its two yardsticks, so nothing is drawn. Revision 80
#   places and draws as revision 79 does. v0.85's set was built again under it, the probes were built afresh on seeds no earlier probe
#   used (from 126001), and the eighty-third blind screen read the set again with pictures that no reader had seen.
# revision 81 (v0.87): a drawing release. v0.86's list (vision/flaws_v086.md) says that by its yardsticks nothing is to be drawn; Sam, who
#   looks at the pictures, disagreed (2026-12-18: "there are still details that need refinement, like hands, tracks facing the wrong
#   way, weird humps on animals backs, and other issues"). No reader of v0.86 had called any of the three a fault, so each was found and is
#   checked by looking at the drawing itself, old beside new. Of the scene's own drawings one changes, behind a switch (sw87, below):
#   TRACKS, the paw prints of the paint tracks (draw.paw_prints). Every print had its three toes above its pad, toward the top of
#   the picture, whichever way the dog went, and the dog walks off sideways; and the left and right paws were set apart along the
#   line walked, so the prints fell in overlapping pairs. Now the toes lead the way the dog walked, from the tray to the dog, worked
#   out on the ground from the line of the prints, and the left and right paws fall to either side of that line. The second is
#   the cast's (builder 0.69.0): the line of the dogs', the cats' and the goat's backs (animals.BACK87). The third, the people's
#   hands, is not in v0.87: a rework that shaped the hand view by view was stopped by Sam on 2026-12-20 ("what is actually needed
#   is a model of a hand" used for everything), and the hands of v0.87 are v0.86's. They are for a later release.
# revision 82 (v0.89): v0.88's list (vision/flaws_v088.md) had two small faults (R10, R11) that are mended here, each behind a switch.
#   PANFLAT (sw89, below; R10): the dustpan beside the giant fork's heap lies flat on the ground (draw.dustpan_flat). Its handle stood up from the
#   back wall, "with its handle in the air", and nobody held it. It is a little longer on the ground than the old one, so a sweeper on a narrow
#   path can come to stand elsewhere, and the pan's far end is kept 8 units inside the paving. The other is the cast's (builder 0.71.0,
#   actions.FORK89; R11): the giant fork's round handle end lies in front of the chest and no longer partly inside it. (The builder has two more, people.SKIRT89 and hand_jobs.SLEEVE89, that no list had.) A fifth drawing, BOWER,
#   was tested blind three times and not taken (vision/isolation_v089.md). No other rule changes.
PLACEMENT_REV = 82
# v0.56: the revision from which v0.56's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>56: "B" the new drawing,
# "O" the drawing as v0.55 had it). The whole-scene bench sets TPDB_REV56=49, to build v0.55's own records again with them.
REV56 = int(__import__("os").environ.get("TPDB_REV56", "50"))
SW56_DEFAULT = {"GREY": "W", "BIKE": "H", "BARROW": "C", "HOSE": "N", "LEAD": "O", "STALKBIRD": "O", "UPW": "O", "TRAIL": "O"}      # a switch that is not named here is "B"; one that its bench did not take is named here with "O"


def sw56(name):
    """The value of v0.56's switch NAME for the record being built: "O" under revision REV56, else TPDB_<NAME>56 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV56:
        return "O"
    if env.get("TPDB_ONLY56") is not None and name not in env["TPDB_ONLY56"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "56", SW56_DEFAULT.get(name, "B"))
# v0.57: the revision from which v0.57's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>57: "B" the new drawing,
# "O" the drawing as v0.56 had it). A whole-picture bench sets TPDB_REV57=50, to build v0.56's own records again with them.
REV57 = int(__import__("os").environ.get("TPDB_REV57", "51"))
SW57_DEFAULT = {"SEAT": "D", "CANBY": "C"}      # a switch that is not named here is "B"; one that its bench did not take is named here with "O"


def sw57(name):
    """The value of v0.57's switch NAME for the record being built: "O" under revision REV57, else TPDB_<NAME>57 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV57:
        return "O"
    if env.get("TPDB_ONLY57") is not None and name not in env["TPDB_ONLY57"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "57", SW57_DEFAULT.get(name, "B"))


# v0.58: the revision from which v0.58's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>58: "B" the new drawing,
# "O" the drawing as v0.57 had it). A whole-picture bench sets TPDB_REV58=51, to build v0.57's own records again with them.
REV58 = int(__import__("os").environ.get("TPDB_REV58", "52"))
SW58_DEFAULT = {"BARROW": "H"}      # a switch that is not named here is "B"; one that its bench did not take is named here with "O"


def sw58(name):
    """The value of v0.58's switch NAME for the record being built: "O" under revision REV58, else TPDB_<NAME>58 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV58:
        return "O"
    if env.get("TPDB_ONLY58") is not None and name not in env["TPDB_ONLY58"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "58", SW58_DEFAULT.get(name, "B"))


# v0.59: the revision from which v0.59's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>59: "B" the new drawing,
# "O" the drawing as v0.58 had it). A whole-picture bench sets TPDB_REV59=52, to build v0.58's own records again with them.
REV59 = int(__import__("os").environ.get("TPDB_REV59", "53"))
SW59_DEFAULT = {"WINDCLEAR": "O", "SPRAY": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw59(name):
    """The value of v0.59's switch NAME for the record being built: "O" under revision REV59, else TPDB_<NAME>59 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV59:
        return "O"
    if env.get("TPDB_ONLY59") is not None and name not in env["TPDB_ONLY59"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "59", SW59_DEFAULT.get(name, "B"))


# v0.60: the revision from which v0.60's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>60: "B" the new drawing,
# "O" the drawing as v0.59 had it). A whole-picture bench sets TPDB_REV60=53, to build v0.59's own records again with them.
REV60 = int(__import__("os").environ.get("TPDB_REV60", "54"))
SW60_DEFAULT = {"ONEBIRD": "O", "SEEP": "C"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw60(name):
    """The value of v0.60's switch NAME for the record being built: "O" under revision REV60, else TPDB_<NAME>60 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV60:
        return "O"
    if env.get("TPDB_ONLY60") is not None and name not in env["TPDB_ONLY60"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "60", SW60_DEFAULT.get(name, "B"))


# v0.61: the revision from which v0.61's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>61: "B" the new drawing,
# "O" the drawing as v0.60 had it). A whole-picture bench sets TPDB_REV61=54, to build v0.60's own records again with them.
REV61 = int(__import__("os").environ.get("TPDB_REV61", "55"))
SW61_DEFAULT = {"HANDLE2": "C", "SLIDEFOOT": "C", "THIEF": "D", "JUMPLOW": "O", "POINTBALL": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw61(name):
    """The value of v0.61's switch NAME for the record being built: "O" under revision REV61, else TPDB_<NAME>61 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV61:
        return "O"
    if env.get("TPDB_ONLY61") is not None and name not in env["TPDB_ONLY61"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "61", SW61_DEFAULT.get(name, "B"))


# v0.62: the revision from which v0.62's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>62: "B" the new drawing,
# "O" the drawing as v0.61 had it). A whole-picture bench sets TPDB_REV62=55, to build v0.61's own records again with them.
REV62 = int(__import__("os").environ.get("TPDB_REV62", "56"))
SW62_DEFAULT = {"TAPALL": "C", "JUMPLINE": "C", "CANARM": "O", "SLIDEIN": "O", "HANDLE": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw62(name):
    """The value of v0.62's switch NAME for the record being built: "O" under revision REV62, else TPDB_<NAME>62 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV62:
        return "O"
    if env.get("TPDB_ONLY62") is not None and name not in env["TPDB_ONLY62"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "62", SW62_DEFAULT.get(name, "B"))


# v0.63: the revision from which v0.63's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>63: "B" the new drawing,
# "O" the drawing as v0.62 had it). A whole-picture bench sets TPDB_REV63=56, to build v0.62's own records again with them.
REV63 = int(__import__("os").environ.get("TPDB_REV63", "57"))
SW63_DEFAULT = {"BOUGH": "O", "WINDTREE": "O", "SEEDS": "O", "BOXLID": "O", "ROLLER63": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw63(name):
    """The value of v0.63's switch NAME for the record being built: "O" under revision REV63, else TPDB_<NAME>63 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV63:
        return "O"
    if env.get("TPDB_ONLY63") is not None and name not in env["TPDB_ONLY63"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "63", SW63_DEFAULT.get(name, "B"))


# v0.64: the revision from which v0.64's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>64: "B" the new drawing,
# "O" the drawing as v0.63 had it). A whole-picture bench sets TPDB_REV64=57, to build v0.63's own records again with them.
REV64 = int(__import__("os").environ.get("TPDB_REV64", "58"))
SW64_DEFAULT = {"SITAIR": "O", "TINSIDE": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw64(name):
    """The value of v0.64's switch NAME for the record being built: "O" under revision REV64, else TPDB_<NAME>64 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV64:
        return "O"
    if env.get("TPDB_ONLY64") is not None and name not in env["TPDB_ONLY64"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "64", SW64_DEFAULT.get(name, "B"))


# v0.65: the revision from which v0.65's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>65: "B" the new drawing,
# "O" the drawing as v0.64 had it). A whole-picture bench sets TPDB_REV65=58, to build v0.64's own records again with them.
REV65 = int(__import__("os").environ.get("TPDB_REV65", "59"))
SW65_DEFAULT = {"PLANTCUE": "O", "GOATROPE": "O", "RUNBENCH": "O", "POINTLAMP": "O", "PRAMPATH": "C"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw65(name):
    """The value of v0.65's switch NAME for the record being built: "O" under revision REV65, else TPDB_<NAME>65 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV65:
        return "O"
    if env.get("TPDB_ONLY65") is not None and name not in env["TPDB_ONLY65"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "65", SW65_DEFAULT.get(name, "B"))


# v0.66: the revision from which v0.66's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>66: "B" the new drawing,
# "O" the drawing as v0.65 had it). A whole-picture bench sets TPDB_REV66=59, to build v0.65's own records again with them.
REV66 = int(__import__("os").environ.get("TPDB_REV66", "60"))
SW66_DEFAULT = {"SWINGFWD": "O", "RUNBENCH": "O", "PANPOUR": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw66(name):
    """The value of v0.66's switch NAME for the record being built: "O" under revision REV66, else TPDB_<NAME>66 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV66:
        return "O"
    if env.get("TPDB_ONLY66") is not None and name not in env["TPDB_ONLY66"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "66", SW66_DEFAULT.get(name, "B"))


# v0.67: the revision from which v0.67's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>67: "B" the new drawing,
# "O" the drawing as v0.66 had it). A whole-picture bench sets TPDB_REV67=60, to build v0.66's own records again with them.
REV67 = int(__import__("os").environ.get("TPDB_REV67", "61"))
SW67_DEFAULT = {"BARROWPOSE": "O", "TREEHOLD": "O", "SWINGSIDE": "O"}      # a switch that is not named here is "B" (RUNNEAR); one that was not taken is named here with "O"
# (BARROWPOSE "B" also needs a cast built with TPDB_PUSH67=B: the release's cast has no such pose)


def sw67(name):
    """The value of v0.67's switch NAME for the record being built: "O" under revision REV67, else TPDB_<NAME>67 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV67:
        return "O"
    if env.get("TPDB_ONLY67") is not None and name not in env["TPDB_ONLY67"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "67", SW67_DEFAULT.get(name, "B"))


# v0.68: the revision from which v0.68's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>68: "B" the new drawing,
# "O" the drawing as v0.67 had it). A whole-picture bench sets TPDB_REV68=61, to build v0.67's own records again with them.
REV68 = int(__import__("os").environ.get("TPDB_REV68", "62"))
SW68_DEFAULT = {"SLIDESEAT": "O", "TREELEAF": "O", "KITELOOP": "O", "SWINGOUT": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw68(name):
    """The value of v0.68's switch NAME for the record being built: "O" under revision REV68, else TPDB_<NAME>68 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV68:
        return "O"
    if env.get("TPDB_ONLY68") is not None and name not in env["TPDB_ONLY68"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "68", SW68_DEFAULT.get(name, "B"))


# v0.69: the revision from which v0.69's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>69: "B" the new drawing,
# "O" the drawing as v0.68 had it). A whole-picture bench sets TPDB_REV69=62, to build v0.68's own records again with them.
REV69 = int(__import__("os").environ.get("TPDB_REV69", "63"))
SW69_DEFAULT = {"RUNLAST": "O", "PONDEND": "O"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw69(name):
    """The value of v0.69's switch NAME for the record being built: "O" under revision REV69, else TPDB_<NAME>69 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV69:
        return "O"
    if env.get("TPDB_ONLY69") is not None and name not in env["TPDB_ONLY69"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "69", SW69_DEFAULT.get(name, "B"))


# v0.70: the revision from which v0.70's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>70: "B" the new drawing,
# "O" the drawing as v0.69 had it). A whole-picture bench sets TPDB_REV70=63, to build v0.69's own records again with them.
REV70 = int(__import__("os").environ.get("TPDB_REV70", "64"))
SW70_DEFAULT = {"TREEFORK": "O", "SWINGSHADE": "B"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw70(name):
    """The value of v0.70's switch NAME for the record being built: "O" under revision REV70, else TPDB_<NAME>70 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV70:
        return "O"
    if env.get("TPDB_ONLY70") is not None and name not in env["TPDB_ONLY70"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "70", SW70_DEFAULT.get(name, "B"))


# v0.75: the revision from which v0.75's placings act, each behind a switch of its own (TPDB_<NAME>75: "B" the new placing, "O" the
# placing as v0.74 had it). A whole-picture bench sets TPDB_REV75=68, to build v0.74's own records again with them.
REV75 = int(__import__("os").environ.get("TPDB_REV75", "69"))
SW75_DEFAULT = {"SEAM": "B"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw75(name):
    """The value of v0.75's switch NAME for the record being built: "O" under revision REV75, else TPDB_<NAME>75 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV75:
        return "O"
    if env.get("TPDB_ONLY75") is not None and name not in env["TPDB_ONLY75"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "75", SW75_DEFAULT.get(name, "B"))


# v0.87: the revision from which v0.87's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>87: "B" the new drawing,
# "O" the drawing as v0.86 had it). TPDB_REV87=80 builds v0.86's own records again with them, to look at old beside new.
REV87 = int(__import__("os").environ.get("TPDB_REV87", "81"))
SW87_DEFAULT = {}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw87(name):
    """The value of v0.87's switch NAME for the record being built: "O" under revision REV87, else TPDB_<NAME>87 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV87:
        return "O"
    if env.get("TPDB_ONLY87") is not None and name not in env["TPDB_ONLY87"].split(","):
        return "O"         # (only the named switches act)
    return env.get("TPDB_" + name + "87", SW87_DEFAULT.get(name, "B"))


# v0.89: the revision from which v0.89's drawings of the scene act, each behind a switch of its own (TPDB_<NAME>89: "B" the new drawing,
# "O" the drawing as v0.88 had it). A whole-picture bench sets TPDB_REV89=81, to build v0.88's own records again with them.
REV89 = int(__import__("os").environ.get("TPDB_REV89", "82"))
SW89_DEFAULT = {"BOWER": "O", "PANFLAT": "B"}      # a switch that is not named here is "B"; one that was not taken is named here with "O"


def sw89(name):
    """The value of v0.89's switch NAME for the record being built: "O" under revision REV89, else TPDB_<NAME>89 or its default."""
    env = __import__("os").environ
    if PLACEMENT_REV < REV89:
        return "O"
    if env.get("TPDB_ONLY89") is not None and name not in env["TPDB_ONLY89"].split(","):
        return "O"         # (a bench arm: only the named switches act)
    return env.get("TPDB_" + name + "89", SW89_DEFAULT.get(name, "B"))


EDGE49 = __import__("os").environ.get("TPDB_EDGE49", "B")      # "O": revision 45's 4 px
EDGE49_PX = int(__import__("os").environ.get("TPDB_EDGE49_PX", "8"))      # the margin; 14 was the first value
POND48 = __import__("os").environ.get("TPDB_POND48", "B")      # "O": revision 44's pond
REEL48 = __import__("os").environ.get("TPDB_REEL48", "B")      # "O": animals may stand over the hose reel, as up to revision 44
EDGE50_Y = float(__import__("os").environ.get("TPDB_EDGE50_Y", "978"))     # revision 50 (EDGE): no figure's ground line lower than this less 8, 970
# (the list's rule: no base lower than 970. Taken by the figure's box, whose foot lies 3 to 10 units under the ground line and up to 39
#  under it for a sweeper, the rule cost the ground's front strip: a grown waver's raised hand clears the garden's fence only from there,
#  and the wave placed on 2 seeds of 8 for 5. By the ground line at 970 it placed on 5 again.)
POND50_SHARE = 0.30    # revision 50 (PONDFIG): how much of the height of a figure of another event may lie above the pond's near edge
FLOAT50_GAP = float(__import__("os").environ.get("TPDB_FLOAT50_GAP", "120"))      # revision 50 (FLOAT): how far a duck keeps from an angler's float, side to side (60 before)
LANE50_BACK = 70       # revision 50 (LANE): how far behind a walker's line, in depth, its lane reaches (26 before)
WORKER = "person.jo"
BACK_STRIP = 90   # revision 22: the strip of open ground behind the horizon line that people on the ground keep out of


def head_box(p):
    """Revision 19: the box round a person's head, from the head-top, eye and mouth anchors (the raised arms left out)."""
    b = p.bbox()
    h = b[3] - b[1]
    if not (p.has_anchor("head_top") and p.has_anchor("mouth")):
        return (b[0], b[1], b[2], b[1] + 0.25 * h)
    ht, mo = p.anchor("head_top"), p.anchor("mouth")
    xs = [ht[0], mo[0]] + [p.anchor(k)[0] for k in ("eye_L", "eye_R") if p.has_anchor(k)]
    cx = (min(xs) + max(xs)) / 2
    w = max(0.16 * h, max(xs) - min(xs) + 0.08 * h)
    return (cx - w / 2, ht[1], cx + w / 2, mo[1] + 0.05 * h)
LEISURE7 = {"about_to_trip"}
LEISURE = {"ball_in_tree", "balloon", "bird_steals", "bucket_hat", "carry_bag", "dog_begs", "drink_bench", "ducks_bread",
           "feed_birds", "fishing", "fly_kite", "hang_laundry", "ice_cream", "ice_cream_drop", "jump", "kick_ball", "kite_in_tree",
           "lost_balloon", "photo", "picnic", "play_catch", "push_stroller", "read_bench", "run", "sitting_on_air", "walk_dog"}
_MASKS, _THIN = {}, {}


def structure_masks(S, exempt=()):
    """Union mask and thin-stroke mask (half resolution, unmirrored) of the setting's standing structures."""
    from . import compose as K
    import numpy as np
    keys = []
    for e in S.elements:
        if e["role"] in K.BACKGROUND_ROLES or e["id"] in K.BACKDROP_IDS or e["id"] in exempt or not e.get("svg"):
            continue
        k = (e["id"], hash(e["svg"]))
        if k not in _MASKS:
            m = K.alpha_mask(dict(e, kind="svg"), False)
            _MASKS[k] = m
            _THIN[k] = K.thin_part(m)
        keys.append(k)
    if not keys:
        return None, None
    return np.logical_or.reduce([_MASKS[k] for k in keys]), np.logical_or.reduce([_THIN[k] for k in keys])


_OUTLINES = {}


def backdrop_outlines(S):
    """Revision 16: where the setting's backdrop draws its dark outlines (hill and hedge lines, the ground's edge, fence
    tops, roofs, awnings, windows, the path's edges), as a half-resolution mask of the composited backdrop."""
    from . import compose as K
    import numpy as np
    els = [(i, e) for i, e in enumerate(S.elements) if e.get("svg") and (e["role"] in K.BACKGROUND_ROLES or e["id"] in K.BACKDROP_IDS)]
    key = tuple((e["id"], hash(e["svg"])) for _, e in els)
    if key not in _OUTLINES:
        body = "".join(e["svg"] for _, e in sorted(els, key=lambda q: (q[1]["z"], q[0])))
        im = np.asarray(K.render_png(K.svg_doc(body), int(D.W * K.MASK_SCALE)).convert("RGB")).astype(int)
        _OUTLINES[key] = (im < 60).all(axis=2)
    return _OUTLINES[key]


# v0.62 (HEADEDGE): POND50_SHARE for a figure moved by Scene.heads_off62, so that the whole head may lie over the water and the edge run under
# the chin (at 0.30 an upright grown figure's chin is on the edge; those that are moved up need 0.31 to 0.36)
POND62_SHARE = float(__import__("os").environ.get("TPDB_POND62_SHARE", "0.37"))
MOVE62 = 70.0          # (HEADEDGE) how far a figure may be moved


class Scene:
    def __init__(self, tier, setting_id, seed, lib, sky="clear"):
        self.tier, self.setting_id, self.seed, self.lib, self.sky = tier, setting_id, seed, lib, sky
        self.rng = random.Random(seed)
        self.S = None
        self.features = set()
        self.assets = {}        # eid -> Placed
        self.svgs = {}          # eid -> element dict
        self.items = []
        self.events = []        # one per template instance (scene load)
        self.fams = set()
        self.variants = []
        self.consumed = set()   # setting entities used as a template's object
        self.checks = {}
        self.templates = []
        self.n_eid = 0
        self.mirror_scene = False
        self.knob = 0           # inference difficulty knob: -1 easier cues, 0 default, +1 harder cues
        self.legib_ok = set()   # (element, person) pairs allowed to overlap: the bench someone sits on, the line they hang washing on
        self.keepout = []
        self.airzones = []
        self.groundzones = []
        self.no_dog = []
        self.ev_of = {}

    def reset_layout(self, seed):
        """Forget every placement (keep the cast and variants) so the layout can be tried again."""
        self.assets, self.svgs, self.items, self.events = {}, {}, [], []
        self.consumed, self.checks = set(), {}
        self.legib_ok = set()
        self.strings = []
        self.stalk_spans = []   # revision 12: the ground between a stalking cat and its bird, kept free of strings
        self.keepout = []       # revision 4: ground boxes no one's feet may stand in (a sprinkler and its spray)
        self.airzones = []      # revision 4: boxes of air no person or animal may enter (around a floating box)
        self.sprayzones = []    # revision 19: (box, depth) of a sprinkler's spray: no person or animal in front of it
        self.floats, self.fish_lines = [], []   # revision 21: anglers' floats and lines, kept clear of ducks
        self.groundthings = []  # revision 20: (box, owner) things of an event lying or standing on the ground: no one else's feet on them
        self.no_dog = []        # revision 6: ground no dog may enter (around a stalking cat)
        self.groundzones = []   # revision 9: boxes nothing placed later may enter, drawn objects included (around the dropped ice cream)
        self.point_lines = []   # revision 14: a pointing hand's line to what it points at, kept clear of people and animals
        self.lanes = []         # revision 14: (box, owner) the ground just ahead of a walker, kept clear of other events
        self.placing = None     # revision 14: the template instance being placed
        self.ev_of = {}         # element id -> the event that drew it
        self.n_eid = 0
        self.rng = random.Random(seed)

    # ------------------------------------------------------------ binding
    def eid(self, base):
        self.n_eid += 1
        return f"{base}_{self.n_eid}"

    def person(self, kinds=None, avoid=(), prefer=()):
        # revision 6: the road worker in the hi-vis vest is cast only in work and outdoor chores (at a
        # picnic, pushing a pram or walking a dog the outfit read as odd)
        if PLACEMENT_REV >= 6 and getattr(self, "binding", None) in LEISURE:
            avoid = tuple(avoid) + (WORKER,)
        # revision 7: nor reading a book as he walks along (the worker "reading or writing in a small red book")
        if PLACEMENT_REV >= 7 and getattr(self, "binding", None) in LEISURE7:
            avoid = tuple(avoid) + (WORKER,)
        # revision 19: nor anywhere in the home garden (painting the fence or pointing at the clouds, "a road worker in a
        # hi-vis vest ... out of place in a home garden")
        if PLACEMENT_REV >= 19 and self.setting_id == "garden":
            avoid = tuple(avoid) + (WORKER,)
        pool = [f for f in self.lib.people(kinds) if f not in self.fams and f not in avoid]
        if not pool:
            raise PlacementError(f"no free person of kind {kinds}")
        if prefer and PLACEMENT_REV >= 4:
            pref = [f for f in pool if f in prefer]
            pool = pref or pool
        f = self.rng.choice(sorted(pool))
        self.fams.add(f)
        return f

    def animal(self, kinds, prefer=()):
        pool = [f for f in self.lib.animals(kinds) if f not in self.fams]
        if PLACEMENT_REV >= 12 and list(kinds) == ["cat"] and "cat_sleeping" in getattr(self, "picked_ids", ()):
            # revision 12: the sleeping cat is always the orange one, whose closed eyes show (when another event had
            # taken it, the small black cat asleep was "hard to make out: cat/kitten or small black dog"); every other
            # cat event leaves it free
            if getattr(self, "binding", None) == "cat_sleeping":
                pool = [f for f in pool if f == "animal.cat_02"]
            else:
                pool = [f for f in pool if f != "animal.cat_02"]
        if PLACEMENT_REV >= 42 and list(kinds) == ["dog"] and "dog_reading" in getattr(self, "picked_ids", ()):
            from . import templates as _TP
            if _TP.READ44 in ("A", "G"):
                # revision 42 (templates.READ44): the reading dog sitting up is always the tan dog; every other dog event leaves it free
                if getattr(self, "binding", None) == "dog_reading":
                    pool = [f for f in pool if f == "animal.dog_01"]
                else:
                    pool = [f for f in pool if f != "animal.dog_01"]
        if not pool:
            raise PlacementError(f"no free animal of kind {kinds}")
        if prefer and PLACEMENT_REV >= 5:
            pref = [f for f in pool if f in prefer]
            if pref:
                pool = pref
        f = self.rng.choice(sorted(pool))
        self.fams.add(f)
        return f

    def need(self, fam, pose, expr, yaw):
        # closed or squeezed-shut eyes hide what someone is looking at: keep them for moments of pure
        # feeling (jumping, swinging, a treat) and open the eyes for every task
        if PLACEMENT_REV >= 14 and fam.startswith("person.") and expr in ("focused", "content", "smile") and pose in READING_POSES:
            expr = "neutral"
        if fam.startswith("person.") and expr in CLOSED_EYES and pose not in EYES_MAY_CLOSE:
            expr = "smile"
        if PLACEMENT_REV >= 26 and fam.startswith("person.") and expr in CLOSED_EYES and pose == "walk_ice_cream":
            expr = "smile"      # revision 26: "Walking with eyes shut is slightly odd"
        if PLACEMENT_REV >= 13 and fam.startswith("person.") and expr == "focused" and pose in HEAD_DOWN_TASKS:
            expr = "neutral"
        v = (fam, pose, expr, int(yaw))
        self.variants.append(v)
        return v

    def name(self, fam):
        return self.lib.label(fam)["everyday_name"]

    def names(self, fam):
        return self.lib.label(fam)["accepted_names"]

    # ------------------------------------------------------------ geometry
    def placed(self, v, X, Y, mirror=False, depth_y=None, eid=None, role="scored"):
        return Placed(self.lib, vid(*v), X, Y, mirror, depth_y, eid, role)

    def mirror_for(self, v, want):
        """Mirror flag so the variant faces `want` (+1 right, -1 left)."""
        p = self.placed(v, 0, 800)
        f = p.facing()
        return f != 0 and f != want

    def scored_boxes(self, ignore=()):
        out = []
        for k, p in self.assets.items():
            if k not in ignore and p.role == "scored":
                out.append((k, p.bbox(), p.z))
        for k, e in self.svgs.items():
            if k not in ignore and e["role"] == "scored" and e.get("bbox"):
                out.append((k, e["bbox"], e["z"]))
        return out

    @staticmethod
    def overlap(a, b):
        w = min(a[2], b[2]) - max(a[0], b[0])
        h = min(a[3], b[3]) - max(a[1], b[1])
        if w <= 0 or h <= 0:
            return 0.0
        inter = w * h
        return inter / max(1.0, min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1])))

    def fits(self, bbox, ignore=(), limit=0.12, margin=8):
        if bbox[0] < margin or bbox[2] > D.W - margin or bbox[1] < margin or bbox[3] > D.H - 4:
            return False
        if PLACEMENT_REV >= 46 and EDGE49 == "B" and bbox[3] > D.H - EDGE49_PX and getattr(getattr(bbox, "asset", None), "family", "").startswith("animal."):
            return False        # revision 46 (EDGE49): an animal's box clear of the picture's foot
        for k, b, _ in self.scored_boxes(ignore):
            if self.overlap(bbox, b) > limit:
                return False
        p = getattr(bbox, "asset", None)
        if p is not None and PLACEMENT_REV >= 2 and p.family.startswith("person.") and not self.clear_of_structures(p):
            return False
        if p is not None and PLACEMENT_REV >= 34 and p.family.startswith("person.") and "gate_knob" in self.S.anchors:
            # revision 34: no face beside the garden gate's knob ("a small dark round shape at the top left of the sweeper's head.
            # It could be a hair bun, or it could be the gate's knob", in two screens on one picture). head_box is drawn round the
            # face, so the back of a head in profile is not in it, and that picture's sweeper still has the knob on his hair
            kx, ky = self.S.anchors["gate_knob"]
            hb = head_box(p)
            if hb[0] - 16 <= kx <= hb[2] + 16 and hb[1] - 16 <= ky <= hb[3] + 16:
                return False
            if PLACEMENT_REV >= 35 and not self.clear_of_knob(p):
                return False
        if p is not None and PLACEMENT_REV >= 4 and p.family.startswith("animal.") and not self.animal_clear(p):
            return False
        if p is not None and PLACEMENT_REV >= 6 and not self.bird_gap(p, bbox, ignore):
            return False
        if p is not None and PLACEMENT_REV >= 18 and p.family.startswith("animal.bird"):
            # revision 18: no bird over or beside a jumper's raised hands (a boy jumping below a perched bird read as
            # reaching for it)
            for z in getattr(self, "no_bird", ()):
                if min(bbox[2], z[2]) > max(bbox[0], z[0]) and min(bbox[3], z[3]) > max(bbox[1], z[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 18 and p.family.startswith("animal.") and not p.m["variant"].get("airborne") \
                and "sandbox" not in getattr(self, "exempt", ()):
            # revision 18: an animal's feet clear of the sandbox frame (a dog's back foot on it)
            sb = next((e["bbox"] for e in self.S.elements if e["id"] == "sandbox" and e.get("bbox")), None)
            if sb is not None:
                feet = (bbox[0], bbox[3] - 0.22 * (bbox[3] - bbox[1]), bbox[2], bbox[3])
                if min(feet[2], sb[2] + 8) > max(feet[0], sb[0] - 8) and min(feet[3], sb[3] + 6) > max(feet[1], sb[1] - 6):
                    return False
        if p is not None and PLACEMENT_REV >= 19 and (p.family.startswith("person.") or p.family.startswith("animal.")) \
                and not p.m["variant"].get("airborne") and "__swim__" not in p.v and not self.clear_of_pond_v19(bbox, p):
            return False
        if p is not None and PLACEMENT_REV >= 19 and p.family.startswith("person.") and "laundry" not in getattr(self, "exempt", ()):
            # revision 19: a head clear of the washing on the line (a shirt behind a man's head read as "part of his
            # outfit")
            lb = next((e["bbox"] for e in self.S.elements if e["id"] == "laundry" and e.get("bbox")), None)
            if lb is not None:
                hd = head_box(p)
                if min(hd[2], lb[2] + 10) > max(hd[0], lb[0] - 10) and min(hd[3], lb[3] + 10) > max(hd[1], lb[1] - 10):
                    return False
        if p is not None and PLACEMENT_REV >= 19 and (p.family.startswith("person.") or p.family.startswith("animal.")) \
                and not p.m["variant"].get("airborne"):
            # revision 19: nobody standing in front of a sprinkler's spray (a goat just in front of the arcs looked as if it
            # were grazing in the spray)
            for k, ky in getattr(self, "sprayzones", ()):
                if p.Y > ky and min(bbox[2], k[2]) > max(bbox[0], k[0]) and min(bbox[3], k[3]) > max(bbox[1], k[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 20 and (p.family.startswith("person.") or p.family.startswith("animal.")) \
                and not p.m["variant"].get("airborne"):
            # revision 20: nobody's feet on another event's thing on the ground (a boy's foot over a wheelbarrow's handles
            # read as "about to trip over / run into" them)
            own = getattr(self, "placing", None)
            if self.feet_on_things(bbox, own):
                return False
        if p is not None and PLACEMENT_REV >= 21 and p.family.startswith("person.") and not self.headon_ok(p):
            # revision 21: no runner and other mover heading straight at each other on one line (a runner and a woman
            # pushing a pram 60 px apart in depth, facing each other, "might bump into each other if neither moves")
            return False
        if p is not None and PLACEMENT_REV >= 21 and p.family.startswith("animal.duck") and not self.clear_of_floats(bbox, p):
            # revision 21: no duck at an angler's float or line ("the duck might go for the bait or get tangled in the line"),
            # and none facing the float ("the duck is facing toward the float, so it may be about to swim over to it")
            return False
        if p is not None and PLACEMENT_REV >= 22 and self.sleeper_by_feet(p):
            return False
        if p is not None and PLACEMENT_REV >= 22 and p.family.startswith("person.") and self.setting_id in ("park", "playground") \
                and not p.m["variant"].get("airborne") and abs(p.Y - p.depth_y) <= 30 and p.Y < self.S.horizon + BACK_STRIP:
            return False
        if p is not None and PLACEMENT_REV >= 6 and p.family.startswith("animal.dog"):
            for z in getattr(self, "no_dog", ()):
                if min(bbox[2], z[2]) > max(bbox[0], z[0]) and min(bbox[3], z[3]) > max(bbox[1], z[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 8 and p.family.startswith("animal.") and not p.m["variant"].get("airborne"):
            # revision 8: no animal on or against a stepping stone (a stone behind a lying dog's back read
            # as a saddle drawn over it)
            for st in self.S.anchors.get("path", {}).get("stones", ()):
                if min(bbox[2], st[2] + 6) > max(bbox[0], st[0] - 6) and min(bbox[3], st[3] + 6) > max(bbox[1], st[1] - 6):
                    return False
        if p is not None and PLACEMENT_REV >= 45 and REEL48 == "B" and p.family.startswith("animal.") and not p.m["variant"].get("airborne") \
                and not self.setting_clear(bbox, only=("hose_reel", "hose_tail")):
            # revision 45 (REEL48): no animal over the hose reel or the end of the hose that hangs from it
            return False
        if p is not None and PLACEMENT_REV >= 9 and p.family.startswith("person.") and not self.clear_of_house_edges(bbox):
            return False
        if p is not None and PLACEMENT_REV >= 10 and p.family.startswith("animal.") and not p.m["variant"].get("airborne") \
                and not self.clear_of_house_edges(bbox):
            # revision 10: animals too (a play-bowing dog's back end "cut off by the house wall")
            return False
        if p is not None and PLACEMENT_REV >= 10 and p.family.startswith("person.") and "pond" not in getattr(self, "exempt", ()) \
                and not self.clear_of_pond_edge(bbox):
            return False
        if p is not None and PLACEMENT_REV >= 45 and POND48 == "B" and p.family.startswith("person.") and "pond" not in getattr(self, "exempt", ()) \
                and not p.m["variant"].get("airborne") and not self.clear_of_pond_v45(bbox):
            return False
        if p is not None and p.Y > EDGE50_Y - 8 and p.family.startswith(("person.", "animal.")) and not p.m["variant"].get("airborne") \
                and "__swim__" not in p.v and sw56("EDGE") != "O":
            # revision 50 (EDGE): no figure with its feet at the picture's foot (twelve figures of v0.55's 99 pictures stood 4 to 12
            # units from it, and a shadow was cut by it). By the figure's ground line and not its box: a sweeper's box reaches up to 39
            # units below the feet with the broom, and by the box the rule took the front of the ground from every such pose
            return False
        if p is not None and p.family.startswith("person.") and "pond" not in getattr(self, "exempt", ()) and not p.m["variant"].get("airborne") \
                and sw56("PONDFIG") != "O" and not self.clear_of_pond_v50(bbox, POND62_SHARE if getattr(self, "nudge62", None) == (p.X, p.Y) else None):
            return False
        if p is not None and p.family.startswith("person.") and sw56("BOXHAND") != "O"                 and not sys.modules["scenegen.templates"].hand_clear56(self, p):
            # revision 50 (templates BOXHAND): nobody placed after the floating box raises a hand within reach of it (a waver's hand
            # pointed at it, and the box was "thrown")
            return False
        if PLACEMENT_REV >= 9:
            for k in getattr(self, "groundzones", ()):
                if min(bbox[2], k[2]) > max(bbox[0], k[0]) and min(bbox[3], k[3]) > max(bbox[1], k[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 9 and self.strings:
            # revision 9: nothing placed after a kite stands on its string (a cat walking the fence where a
            # flying kite's string crossed it)
            for (ax, ay), (bx, by) in self.strings:
                n = max(2, int(math.hypot(bx - ax, by - ay) / 12))
                if any(bbox[0] - 8 <= ax + (bx - ax) * t / n <= bbox[2] + 8 and bbox[1] - 8 <= ay + (by - ay) * t / n <= bbox[3] + 8
                       for t in range(n + 1)):
                    return False
        if p is not None and PLACEMENT_REV >= 12 and (p.family.startswith("person.") or p.family.startswith("animal.")) \
                and "seesaw" in self.S.anchors and not ({"seesaw", "bench"} & set(getattr(self, "exempt", ()))):
            # revision 12: nobody stands at the seesaw's plank or its ends, ridden or not (by an empty seesaw a girl
            # "could look as if she is standing on it", a man "might be sitting in front of the seesaw's low end"); people
            # at the bench behind it are left to the bench's own rules
            sb = next((e["bbox"] for e in self.S.elements if e["id"] == "seesaw" and e.get("bbox")), None)
            if sb is not None:
                s_ = D.sz(self.S.anchors["seesaw"]["depth"])
                room = (sb[0] - 45 * s_, sb[1] - 30 * s_, sb[2] + 45 * s_, sb[3] + 15 * s_)
                if min(bbox[2], room[2]) > max(bbox[0], room[0]) and min(bbox[3], room[3]) > max(bbox[1], room[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 4:
            for k in getattr(self, "airzones", ()):
                if min(bbox[2], k[2]) > max(bbox[0], k[0]) and min(bbox[3], k[3]) > max(bbox[1], k[1]):
                    return False
        if p is not None and PLACEMENT_REV >= 4 and getattr(self, "keepout", None):
            feet = (bbox[0], bbox[3] - 0.25 * (bbox[3] - bbox[1]), bbox[2], bbox[3])
            for k in self.keepout:
                if min(feet[2], k[2]) > max(feet[0], k[0]) and min(feet[3], k[3]) > max(feet[1], k[1]):
                    return False
        if PLACEMENT_REV >= 14 and not self.rev14_ok(bbox, p):
            return False
        return True

    # ------------------------------------------------------------ revision 14
    LANE_STRUCT = ("lamp", "tree", "tree_small", "stall", "swing", "swing_seat", "slide", "seesaw", "feeder", "hose_reel", "bench",
                   "clothesline", "sandbox", "pond", "bike_rack", "bicycle")

    def rev14_ok(self, bbox, p):
        """Revision 14: nothing of another event in the ground just ahead of a walker; no person or animal across a
        pointing hand's line to what it points at; and no person or animal over the feet of one of another event, nor
        with its own feet under one (a goat grazing over a woman's feet stood "partly through her legs")."""
        own = getattr(self, "placing", None)
        for z, who in getattr(self, "lanes", ()):
            if who is not own and min(bbox[2], z[2]) > max(bbox[0], z[0]) and min(bbox[3], z[3]) > max(bbox[1], z[1]):
                return False
        if p is None or not (p.family.startswith("person.") or p.family.startswith("animal.")):
            return True
        if PLACEMENT_REV >= 24 and p.family.startswith("person."):
            # revision 24: nobody up against a lamp post, in front of it or beside it, whatever the depth ("the post looks almost as if
            # it grows out of his shoulder", "she almost looks attached to it", "her foot and the post's base are almost touching")
            for e in self.S.elements:
                if e["id"] == "lamp" and e.get("bbox"):
                    cx = (e["bbox"][0] + e["bbox"][2]) / 2
                    m = 8 + 22 * D.sz(p.Y)
                    if bbox[0] - m < cx < bbox[2] + m:
                        return False
        g = (bbox[0] - 34, bbox[1] - 34, bbox[2] + 34, bbox[3] + 34)
        for a, b, who in getattr(self, "point_lines", ()):
            if who is own:
                continue
            n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 10))
            if any(g[0] <= a[0] + (b[0] - a[0]) * t / n <= g[2] and g[1] <= a[1] + (b[1] - a[1]) * t / n <= g[3] for t in range(n + 1)):
                return False
        if (p.family.startswith("animal.") and p.m["variant"].get("airborne")) or abs(p.Y - p.depth_y) > 30:
            return True
        for k, a in self.assets.items():
            if a is p or k not in self.ev_of or not (a.family.startswith("person.") or a.family.startswith("animal.")):
                continue
            # (only figures standing on the ground: a cat on the fence top or a bird on a lamp has no feet on the lawn)
            if (a.family.startswith("animal.") and a.m["variant"].get("airborne")) or abs(a.Y - a.depth_y) > 30:
                continue
            ab = a.bbox()
            if self.over_feet(bbox, ab) or self.over_feet(ab, bbox):
                return False
            if PLACEMENT_REV >= 16 and abs(a.Y - p.Y) < 40 * D.sz(p.Y) and min(bbox[2], ab[2]) + 6 > max(bbox[0], ab[0]) \
                    and min(bbox[3], ab[3]) > max(bbox[1], ab[1]):
                # revision 16: and figures of different events at the same depth stand apart, not in each other (a man
                # reading as he walked and a catcher beside him were "squashed together, one partly inside the other")
                return False
            if PLACEMENT_REV >= 19 and abs(a.Y - p.Y) < 80 * D.sz(p.Y):
                # revision 19: and up to about 80 px apart in depth, the nearer figure off the farther one's head and shoulders
                # (a dog walker 60 px in front of a reading man "overlap closely"; a goat behind a man "attached to his
                # shoulder")
                far_q, near_b = (a, bbox) if a.Y < p.Y else (p, ab)
                fb = far_q.bbox()
                hd = head_box(far_q) if far_q.family.startswith("person.") else (fb[0], fb[1], fb[2], fb[1] + 0.35 * (fb[3] - fb[1]))
                hd = (hd[0], hd[1], hd[2], hd[3] + 0.12 * (fb[3] - fb[1]))      # and the shoulders
                if min(near_b[2], hd[2]) > max(near_b[0], hd[0]) and min(near_b[3], hd[3]) > max(near_b[1], hd[1]):
                    return False
        if PLACEMENT_REV >= 15 and "bench" not in getattr(self, "exempt", ()):
            # revision 15: and no feet on, under or just behind a bench of the setting at the same depth (a man whose feet
            # met the bench's back edge was "standing behind it or partly overlapping it"; a dog by the door "on the
            # doorstep behind the bench or perched on top of the bench")
            for e in self.S.elements:
                if e["id"] == "bench" and e.get("bbox"):
                    eb = e["bbox"]
                    grown = (eb[0] - 6, eb[1], eb[2] + 6, eb[3] + 14)
                    if self.over_feet(grown, bbox):
                        return False
        return True

    @staticmethod
    def over_feet(a, b):
        """Revision 14: box a meets the feet of the figure in box b (its lowest sixth, a little in from the sides)."""
        w, h = b[2] - b[0], b[3] - b[1]
        f = (b[0] + 0.12 * w, b[3] - 0.16 * h, b[2] - 0.12 * w, b[3] + 4)
        return min(a[2], f[2]) > max(a[0], f[0]) and min(a[3], f[3]) > max(a[1], f[1])

    def lane(self, p):
        """Revision 14: the ground just ahead of a walker's leading foot (a pram pusher's reaches past the pram)."""
        pose = p.v.split("__")[1]
        if pose not in WALK_POSES or abs(p.Y - p.depth_y) > 30:
            return None
        f = p.facing()
        if f == 0:
            return None
        s = D.sz(p.Y)
        b = p.bbox()
        front = b[2] if f > 0 else b[0]
        if p.family.startswith("person.") and p.has_anchor("foot_L") and p.has_anchor("foot_R"):
            front = f * max(p.anchor("foot_L")[0] * f, p.anchor("foot_R")[0] * f)
        L = (300 if pose == "push" else 230 if pose == "run" else 170) * s
        x0, x1 = sorted((front + f * 4, front + f * L))
        # revision 15: a pram's lane also takes in the ground a little behind its own line, where the tall pram passes in
        # front of whoever stands there (a pram "heading toward the birds and the man feeding them" 80 px behind it)
        back = 90 if (pose == "push" and PLACEMENT_REV >= 15) else 26
        if pose == "run" and PLACEMENT_REV >= 18:
            # revision 18: a runner's lane longer, and deeper behind and in front of its line (running at a bench, a woman
            # "might come close to him or trip over his feet" 115 px behind her line; running at two children, she seemed
            # to run "toward the jumping girl")
            x0, x1 = sorted((front + f * 4, front + f * 300 * s))
            # revision 21: deeper still behind (a runner whose lane ended 25 px short of a cat stalking a bird behind her line
            # seemed to be running "toward the cat and bird, perhaps to stop the cat")
            back = 220 if PLACEMENT_REV >= 21 else 150
            return (max(0.0, x0), p.Y - back * s, min(float(D.W), x1), p.Y + 50 * s)
        if sw56("LANE") != "O":
            # revision 50 (LANE): a walker's lane deeper behind its line and a little in front of it (a child walking with an ice cream
            # came up 30 units in front of a bird that a man was feeding: "heading straight at" it, v0.55 picture 21, three readers)
            return (max(0.0, x0), p.Y - max(back, LANE50_BACK) * s, min(float(D.W), x1), p.Y + 30 * s)
        return (max(0.0, x0), p.Y - back * s, min(float(D.W), x1), p.Y + 16 * s)

    def clear_of_knob(self, p, pad=16, r_knob=7):
        """Revision 35: no pixel of the figure's drawing within pad of the gate knob's edge (revision 34's face box missed the back of a head)."""
        from . import compose as K
        import numpy as np
        kx, ky = self.S.anchors["gate_knob"]
        r = r_knob + pad
        b = p.bbox()
        if not (b[0] - r <= kx <= b[2] + r and b[1] - r <= ky <= b[3] + r):
            return True
        m = K.asset_mask(p, False)
        s = K.MASK_SCALE
        X0, X1 = max(0, int((kx - r) * s)), min(m.shape[1], int((kx + r) * s) + 2)
        Y0, Y1 = max(0, int((ky - r) * s)), min(m.shape[0], int((ky + r) * s) + 2)
        yy, xx = np.mgrid[Y0:Y1, X0:X1]
        near = ((xx + 0.5) / s - kx) ** 2 + ((yy + 0.5) / s - ky) ** 2 <= r * r
        return not bool((m[Y0:Y1, X0:X1] & near).any())

    def feet_clear_of(self, bb, ignore=(), pad=8):
        """Revision 35: no placed figure on the ground (other than those in ignore) has its feet on the box bb."""
        for k, q in self.assets.items():
            if k in ignore or not getattr(q, "family", "").startswith(("person.", "animal.")) or q.m["variant"].get("airborne"):
                continue
            b = q.bbox()
            h = b[3] - b[1]
            feet = (b[0], b[3] - 0.14 * h, b[2], b[3] + 4)
            if min(feet[2], bb[2] + pad) > max(feet[0], bb[0] - pad) and min(feet[3], bb[3] + pad) > max(feet[1], bb[1] - pad):
                return False
        return True

    def feet_on_things(self, bbox, own=None, pad=8):
        """Revision 20: the feet box of a figure's bbox meets a thing of another event on the ground."""
        h = bbox[3] - bbox[1]
        feet = (bbox[0], bbox[3] - 0.14 * h, bbox[2], bbox[3] + 4)
        for b, who in getattr(self, "groundthings", ()):
            if who is own:
                continue
            if min(feet[2], b[2] + pad) > max(feet[0], b[0] - pad) and min(feet[3], b[3] + pad) > max(feet[1], b[1] - pad):
                return True
        return False

    def headon_ok(self, p):
        """Revision 21: a runner and anyone else moving (walking, pushing, running) do not face each other on one line."""
        pose = p.v.split("__")[1]
        if pose not in WALK_POSES:
            return True
        f = p.facing()
        if not f:
            return True
        s = D.sz(p.Y)
        for k, q in self.assets.items():
            if q is p or k not in self.ev_of or not getattr(q, "family", "").startswith("person."):
                continue
            pq = q.v.split("__")[1]
            if pq not in WALK_POSES or "run" not in (pose, pq):
                continue
            if abs(q.Y - p.Y) < 60 * s:
                # and a runner keeps a clear gap from any other mover beside her on her line (running past a man with a pram
                # "side by side and almost touching but moving in opposite directions")
                a_, b_ = p.bbox(), q.bbox()
                if max(a_[0], b_[0]) - min(a_[2], b_[2]) < 50 * s:
                    return False
            fq = q.facing()
            if not fq or (fq > 0) == (f > 0):
                continue
            if abs(q.Y - p.Y) > 90 * s:
                continue
            if (q.X - p.X) * f > 0:          # the other is ahead of this one, and (facing back) this one ahead of it
                return False
        return True

    def feet_zone(self, q):
        """Revision 22: the ground round a walker's feet, on both sides of him and in depth."""
        s = D.sz(q.Y)
        b = q.bbox()
        x0, x1 = b[0], b[2]
        if q.has_anchor("foot_L") and q.has_anchor("foot_R"):
            xs = (q.anchor("foot_L")[0], q.anchor("foot_R")[0])
            x0, x1 = min(xs), max(xs)
        return (x0 - 170 * s, q.Y - 70 * s, x1 + 170 * s, q.Y + 50 * s)

    def sleeper_by_feet(self, p):
        """Revision 22: p is a sleeping animal at the feet of another event's walker, or a walker with another event's
        sleeping animal at its feet. (An event's own animal is not in ev_of until the event is placed.)"""
        pose = p.v.split("__")[1]
        if p.family.startswith("animal.") and pose.startswith("sleep"):
            return any(k in self.ev_of and q.family.startswith("person.") and q.v.split("__")[1] in WALK_POSES
                       and self.overlap(self.feet_zone(q), p.bbox()) > 0 for k, q in self.assets.items())
        if p.family.startswith("person.") and pose in WALK_POSES:
            return any(k in self.ev_of and q.family.startswith("animal.") and q.v.split("__")[1].startswith("sleep")
                       and self.overlap(self.feet_zone(p), q.bbox()) > 0 for k, q in self.assets.items())
        return False

    def clear_of_floats(self, bbox, p=None, gap=60):
        """Revision 21: a box clear of every angler's float and line (floats: (x, y) points, lines: (a, b) segments); a duck
        given as p also faces away from every float."""
        if sw56("FLOAT") != "O":
            gap = FLOAT50_GAP       # revision 50 (FLOAT): 70 units from the float a duck was still "by" it (v0.55 picture 56, three readers)
        g = (bbox[0] - gap, bbox[1] - gap * 0.6, bbox[2] + gap, bbox[3] + gap * 0.6)
        for (x, y) in getattr(self, "floats", ()):
            if g[0] <= x <= g[2] and g[1] <= y <= g[3]:
                return False
            if p is not None and self.faces_toward(p, x):
                return False
        for a, b in getattr(self, "fish_lines", ()):
            n = max(2, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 10))
            if any(bbox[0] - 14 <= a[0] + (b[0] - a[0]) * t / n <= bbox[2] + 14 and bbox[1] - 14 <= a[1] + (b[1] - a[1]) * t / n <= bbox[3] + 14
                   for t in range(n + 1)):
                return False
        return True

    @staticmethod
    def faces_toward(p, x):
        """Revision 21: p (an animal or person) is turned toward the point at image x."""
        f = p.facing()
        b = p.bbox()
        return bool(f) and (x - (b[0] + b[2]) / 2) * f > 0

    def lanes_ok(self, *ps):
        """Revision 14: each walker's lane is clear of other events' people, animals and things, and of standing
        structures (a pram "heads straight into the lamp post")."""
        own = getattr(self, "placing", None)
        if PLACEMENT_REV < 14 or (own is not None and own.id == "about_to_trip"):
            return True
        for p in ps:
            z = self.lane(p)
            if z is None:
                continue
            if any(k in self.ev_of and self.overlap(z, a.bbox()) > 0 for k, a in self.assets.items()):
                return False
            if any(k in self.ev_of and e.get("bbox") and e["role"] in ("scored", "filler", "setting") and self.overlap(z, e["bbox"]) > 0
                   for k, e in self.svgs.items()):
                return False
            if PLACEMENT_REV >= 18 and p.v.split("__")[1] == "run":
                # (the deeper part of a runner's lane is for people, animals and things; a structure is in the way only on
                # the runner's own line)
                s_ = D.sz(p.Y)
                z = (z[0], p.Y - 26 * s_, z[2], p.Y + 16 * s_)
                # and no flower bed or rock on that line (a runner heading straight into the park's flower bed)
                low = tuple(e["id"] for e in self.S.elements if e["id"] == "flowers" or e["id"].startswith("filler_"))
                zl = z
                if PLACEMENT_REV >= 20:
                    # revision 20: anywhere on that line up to the picture's edge (a runner 400 px short of the flower bed
                    # was "heading straight for the flower bed and about to trample it")
                    f_ = p.facing() or 1
                    zl = (z[0], z[1], float(D.W), z[3]) if f_ > 0 else (0.0, z[1], z[2], z[3])
                if low and not self.setting_clear(zl, only=low):
                    return False
            if not self.setting_clear(z, only=self.LANE_STRUCT):
                return False
        return True

    def add_lanes(self, *ps):
        own = getattr(self, "placing", None)
        if PLACEMENT_REV < 14 or (own is not None and own.id == "about_to_trip"):
            return
        for p in ps:
            z = self.lane(p)
            if z is not None:
                self.lanes.append((z, own))

    def bird_gap(self, p, bbox, ignore=(), gap=14):
        """Revision 6: a songbird keeps a gap from the people of other events, and they from it (a blue
        bird drawn against a kite-flyer's shoulder read as a cap)."""
        mine = p.family
        if not (mine.startswith("person.") or mine.startswith("animal.bird")):
            return True
        g = (bbox[0] - gap, bbox[1] - gap, bbox[2] + gap, bbox[3] + gap)
        for k, a in self.assets.items():
            if k in ignore or k not in self.ev_of or a is p:
                continue
            other = a.family
            if (mine.startswith("person.") and other.startswith("animal.bird")) or (mine.startswith("animal.bird") and other.startswith("person.")):
                b = a.bbox()
                if min(g[2], b[2]) > max(g[0], b[0]) and min(g[3], b[3]) > max(g[1], b[1]):
                    return False
        return True

    def path_clear(self, pts, r=4):
        """True if no standing structure lies within r mask pixels of any of the points (full-resolution px)."""
        from . import compose as K
        U, _ = structure_masks(self.S, getattr(self, "exempt", ()))
        if U is None:
            return True
        k = K.MASK_SCALE
        for x, y in pts:
            xi, yi = int(x * k), int(y * k)
            y0, y1, x0, x1 = max(0, yi - r), min(U.shape[0], yi + r + 1), max(0, xi - r), min(U.shape[1], xi + r + 1)
            if y1 > y0 and x1 > x0 and U[y0:y1, x0:x1].any():
                return False
        return True

    def touch_clear(self, p, U, touch_px=12, c=3):
        """Revision 4: nobody touches a standing structure their event does not use, with any part of
        the body (a man sitting on air with his back against a tree trunk seemed to lean on it; a camera
        against a trunk; feet against the end of a seesaw)."""
        from . import compose as K
        from scipy.ndimage import binary_dilation
        m = K.asset_mask(p, False)
        ys, xs = np.nonzero(m)
        if not ys.size:
            return True
        y0, y1 = max(0, ys.min() - c), min(m.shape[0], ys.max() + c + 1)
        x0, x1 = max(0, xs.min() - c), min(m.shape[1], xs.max() + c + 1)
        ring = binary_dilation(m[y0:y1, x0:x1], iterations=c)
        return int((ring & U[y0:y1, x0:x1]).sum()) <= touch_px

    def animal_clear(self, p, touch_px=8):
        """Revision 4: an animal on the ground keeps a clearance from every standing structure its event
        does not use (a lamp post seemed to stand on a dog's back, a dog's nose touched the end of the
        slide, a cat behind a bench seemed to lie on top of it)."""
        from . import compose as K
        from scipy.ndimage import binary_dilation
        if p.m["variant"].get("airborne") or not self.S.walkable(p.X, p.Y):
            return True
        U, _ = structure_masks(self.S, getattr(self, "exempt", ()))
        if U is None:
            return True
        m = K.asset_mask(p, False)
        ys, xs = np.nonzero(m)
        if not ys.size:
            return True
        c = K.CLEAR_PX
        y0, y1 = max(0, ys.min() - c), min(m.shape[0], ys.max() + c + 1)
        x0, x1 = max(0, xs.min() - c), min(m.shape[1], xs.max() + c + 1)
        ring = binary_dilation(m[y0:y1, x0:x1], iterations=c)
        return int((ring & U[y0:y1, x0:x1]).sum()) <= touch_px

    def on_element(self, eid, x, y):
        """True if (x, y) falls on the drawn setting element `eid` (the path, say)."""
        from . import compose as K
        for e in self.S.elements:
            if e["id"] == eid and e.get("svg"):
                k = (e["id"], hash(e["svg"]))
                if k not in _MASKS:
                    _MASKS[k] = K.alpha_mask(dict(e, kind="svg"), False)
                    _THIN[k] = K.thin_part(_MASKS[k])
                m = _MASKS[k]
                xi, yi = int(x * K.MASK_SCALE), int(y * K.MASK_SCALE)
                return 0 <= yi < m.shape[0] and 0 <= xi < m.shape[1] and bool(m[yi, xi])
        return False

    def air_clear(self, box, max_px=6, use_exempt=False):
        """True if no standing structure of the setting reaches into `box` (full-resolution px); with
        use_exempt, the structures the current event uses are left out."""
        from . import compose as K
        U, _ = structure_masks(self.S, getattr(self, "exempt", ()) if use_exempt else ())
        if U is None:
            return True
        sc_ = K.MASK_SCALE
        x0, y0 = max(0, int(box[0] * sc_)), max(0, int(box[1] * sc_))
        x1, y1 = min(U.shape[1], int(box[2] * sc_) + 1), min(U.shape[0], int(box[3] * sc_) + 1)
        if x1 <= x0 or y1 <= y0:
            return True
        return int(U[y0:y1, x0:x1].sum()) <= max_px

    SKY_SKIP = ("sky", "ground", "path", "pond", "blanket", "sandbox")

    def setting_clear(self, box, only=None, skip=SKY_SKIP, max_px=2):
        """Revision 8: True if no element of the setting (backdrops such as the house, buildings and
        clouds included, unlike air_clear) has drawn pixels inside `box`; `only` limits the check to
        those element ids."""
        from . import compose as K
        sc_ = K.MASK_SCALE
        x0, y0 = max(0, int(box[0] * sc_)), max(0, int(box[1] * sc_))
        for e in self.S.elements:
            if not e.get("svg") or (only is not None and e["id"] not in only) or (only is None and e["id"] in skip):
                continue
            b = e.get("bbox")
            if b and (b[2] < box[0] or b[0] > box[2] or b[3] < box[1] or b[1] > box[3]):
                continue
            k = (e["id"], hash(e["svg"]))
            if k not in _MASKS:
                _MASKS[k] = K.alpha_mask(dict(e, kind="svg"), False)
                _THIN[k] = K.thin_part(_MASKS[k])
            m = _MASKS[k]
            x1, y1 = min(m.shape[1], int(box[2] * sc_) + 1), min(m.shape[0], int(box[3] * sc_) + 1)
            if x1 > x0 and y1 > y0 and int(m[y0:y1, x0:x1].sum()) > max_px:
                return False
        return True

    def outline_clear(self, box, max_px=2):
        """Revision 16: True if no outline of the setting's backdrop runs through `box` (a waving hand on the dark line
        of the hedge behind it read as "holding a string")."""
        from . import compose as K
        m = backdrop_outlines(self.S)
        sc_ = K.MASK_SCALE
        x0, y0 = max(0, int(box[0] * sc_)), max(0, int(box[1] * sc_))
        x1, y1 = min(m.shape[1], int(box[2] * sc_) + 1), min(m.shape[0], int(box[3] * sc_) + 1)
        if x1 <= x0 or y1 <= y0:
            return True
        return int(m[y0:y1, x0:x1].sum()) <= max_px

    def clear_of_pond_edge(self, box):
        """Revision 10: nobody stands with the feet on the pond's front rim (a man overlapping the edge of
        the pond, a woman "about to step into the water")."""
        for e in self.S.elements:
            if e["id"] != "pond" or not e.get("bbox"):
                continue
            b = e["bbox"]
            fx = (box[0] + box[2]) / 2
            if b[0] - 10 < fx < b[2] + 10 and b[3] - 30 < box[3] < b[3] + 28:
                return False
        return True

    def clear_of_pond_v45(self, box):
        """Revision 45 (POND48): a person in front of the pond has the legs clear of the water: the hips (half the figure's height above
        the feet) lie below the pond's near edge at the figure's own place."""
        A = self.S.anchors.get("pond")
        if not A or "center" not in A:
            return True
        (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
        fx = (box[0] + box[2]) / 2
        if abs(fx - cx) >= rx + 12 or box[3] < cy:
            return True
        t = min(1.0, abs(fx - cx) / rx)
        return box[3] - 0.5 * (box[3] - box[1]) > cy + ry * (1 - t * t) ** 0.5 + 4

    def clear_of_pond_v50(self, box, share=None):
        """Revision 50 (PONDFIG): a person of another event in front of the pond covers its near edge with the head and shoulders at
        the most: no more than POND50_SHARE of the figure's height lies above the pond's near edge at the figure's own place."""
        A = self.S.anchors.get("pond")
        if not A or "center" not in A:
            return True
        (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
        fx = (box[0] + box[2]) / 2
        if abs(fx - cx) >= rx + 12 or box[3] < cy:
            return True
        t = min(1.0, abs(fx - cx) / rx)
        near = cy + ry * (1 - t * t) ** 0.5
        return near - box[1] <= (POND50_SHARE if share is None else share) * (box[3] - box[1])

    def run_clear50(self, boxes, ignore=(), beds=True):
        """Revision 50 (HOSERUN): a hose's run on the ground, given as boxes along it, crosses no flower bed and lies under no figure
        but those in ignore (v0.55: the sprinkler's hose ran under a flower bed, picture 41, and a sleeping dog lay on it, picture 57)."""
        bed = [e["bbox"] for e in self.S.elements if e["id"] == "flowers" and e.get("bbox")] if beds else []
        for b in boxes:
            for z in bed:
                if min(b[2], z[2]) > max(b[0], z[0]) and min(b[3], z[3]) > max(b[1], z[1]):
                    return False
            for k, q in self.assets.items():
                if k in ignore or not getattr(q, "family", "").startswith(("person.", "animal.")) or q.m["variant"].get("airborne"):
                    continue
                qb = q.bbox()
                h = qb[3] - qb[1]
                z = (qb[0] - 6, qb[3] - (0.6 if q.family.startswith("animal.") else 0.16) * h, qb[2] + 6, qb[3] + 8)
                if min(b[2], z[2]) > max(b[0], z[0]) and min(b[3], z[3]) > max(b[1], z[1]):
                    return False
        return True

    def clear_of_pond_v19(self, box, p):
        """Revision 19: a person or animal clear of the pond's cattails (one "poking up just behind the young person's head",
        others "at his hip"), and with the feet not on or inside its rim at the sides either ("overlaps the right edge of the
        pond ... he may be standing in or at the water")."""
        A = self.S.anchors.get("pond")
        if not A or "center" not in A:
            return True
        (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
        base = cy + 0.25 * ry
        for d0, d1 in ((-0.92, -0.86), (0.88, 0.93)):
            z = (cx + d0 * rx - 26, base - 64, cx + d1 * rx + 26, base + 8)
            if min(box[2], z[2]) > max(box[0], z[0]) and min(box[3], z[3]) > max(box[1], z[1]):
                return False
        if "pond" in getattr(self, "exempt", ()):
            return True
        fx, fy = (box[0] + box[2]) / 2, box[3]
        return ((fx - cx) / (rx * 1.08)) ** 2 + ((fy - cy) / (ry * 1.25)) ** 2 > 1.0

    def clear_of_house_edges(self, box, margin=18):
        """Revision 9: a person stands either wholly in front of the house wall or clear of it, never across
        its side edge (a waver whose raised hand met the house corner read as peeking round it)."""
        for e in self.S.elements:
            if e["id"] != "house" or not e.get("bbox"):
                continue
            b = e["bbox"]
            if box[1] >= b[3]:
                continue
            for edge in (b[0] + 5, b[2] - 5):
                if 8 < edge < D.W - 8 and box[0] - margin < edge < box[2] + margin:
                    return False
        return True

    def clear_of_setting(self, box, ids, margin=0):
        """Revision 8: True if `box`, grown by `margin`, meets none of the bounding boxes of the setting
        elements `ids` (or of the boxes listed under those anchor names)."""
        g = (box[0] - margin, box[1] - margin, box[2] + margin, box[3] + margin)
        boxes = [e["bbox"] for e in self.S.elements if e["id"] in ids and e.get("bbox")]
        for i in ids:
            a = self.S.anchors.get(i)
            if isinstance(a, list):
                boxes += a
        return not any(min(g[2], b[2]) > max(g[0], b[0]) and min(g[3], b[3]) > max(g[1], b[1]) for b in boxes)

    def clear_of_structures(self, p, head_limit=0.10, cross_px=30):
        """The legibility rules (compose.legibility) checked against the setting's standing structures
        while placing, so a layout is not built only to be thrown away at the end."""
        from . import compose as K
        import numpy as np
        U, TH = structure_masks(self.S, getattr(self, "exempt", ()))
        m = K.asset_mask(p, False)
        m_full = m
        if U is None:
            if PLACEMENT_REV < 4:
                return True
            U = TH = np.zeros_like(m)
        sc_ = K.MASK_SCALE
        ht, em = p.anchor("head_top"), p.eye_mid()
        r = max(6.0, (em[1] - ht[1]) * 1.30)
        hx = (ht[0] + em[0]) / 2
        X0, X1 = int(max(0, hx - r) * sc_), int(min(D.W, hx + r) * sc_) + 1
        Y0, Y1 = int(max(0, ht[1]) * sc_), int((ht[1] + 2.15 * r) * sc_) + 1
        head = m[Y0:Y1, X0:X1]
        npx = int(head.sum())
        if npx >= 12 and int((head & U[Y0:Y1, X0:X1]).sum()) / npx > head_limit:
            return False
        if PLACEMENT_REV >= 4:
            body_px = int(m.sum())
            hands = [p.anchor(h) for h in ("hand_L_grip", "hand_R_grip") if p.has_anchor(h)]
            if not K.clearance_ok(m, TH, (X0, Y0, X1, Y1), hands):
                return False
            # nor may a hand come within 18 px of any structure the event does not use (a raised hand
            # against a tree's foliage read as touching it)
            c = K.CLEAR_PX + 3
            for hx, hy in hands:
                cx, cy = int(hx * sc_), int(hy * sc_)
                if int(U[max(0, cy - c):cy + c + 1, max(0, cx - c):cx + c + 1].sum()) > 3:
                    return False
            # nobody's feet or hands against another person's head, either way round
            c = K.PERSON_CLEAR_PX
            for q in self.assets.values():
                if q is p or q.id == p.id or not q.family.startswith("person."):
                    continue
                mq = K.asset_mask(q, False)
                if int(mq[max(0, Y0 - c):Y1 + c, max(0, X0 - c):X1 + c].sum()) > 25:
                    return False
                qt, qe = q.anchor("head_top"), q.eye_mid()
                qr = max(6.0, (qe[1] - qt[1]) * 1.30)
                qx = (qt[0] + qe[0]) / 2
                qX0, qX1 = int(max(0, qx - qr) * sc_), int(min(D.W, qx + qr) * sc_) + 1
                qY0, qY1 = int(max(0, qt[1]) * sc_), int((qt[1] + 2.15 * qr) * sc_) + 1
                if int(m[max(0, qY0 - c):qY1 + c, max(0, qX0 - c):qX1 + c].sum()) > 25:
                    return False
        rows = np.nonzero(m.any(axis=1))[0]
        legs_m = K.legs_of(m)
        if rows.size:
            cut = int(rows.max() - 0.07 * (rows.max() - rows.min()))
            m = m.copy()
            m[cut:, :] = False
        if PLACEMENT_REV >= 4 and body_px and int((U & m).sum()) > K.BODY_LIMIT * body_px:
            return False
        if PLACEMENT_REV >= 4 and not self.touch_clear(p, U):
            return False
        if PLACEMENT_REV >= 4 and not self.legs_clear(p, legs_m):
            return False
        if PLACEMENT_REV >= 17:
            # revision 17: a gap between a person and the thin parts (poles, legs, rails) of standing structures the
            # event does not use: a woman "tightly overlapping the lamp post", a photographer "inside the swing frame"
            from scipy.ndimage import binary_dilation
            if int((TH & binary_dilation(m_full, iterations=4)).sum()) > 4:
                return False
            if not self.clear_of_stall(p):
                return False
        return int((TH & m).sum()) <= cross_px

    def clear_of_stall(self, p):
        """Revision 17: nobody stands among the market stall's legs: anyone across its width stands well in front of it
        (a man against the stall's back legs)."""
        if "stall" in getattr(self, "exempt", ()):
            return True
        bb = p.bbox()
        for e in self.S.elements:
            if e["id"] == "stall" and e.get("bbox"):
                b = e["bbox"]
                if min(bb[2], b[2] + 8) > max(bb[0], b[0] - 8) and bb[3] < b[3] + 40 * D.sz(b[3]):
                    return False
                # no hand over the crates of fruit (a runner's hand on the apples looked like snatching one)
                s_ = D.sz(b[3])
                top = b[3] - 96 * s_
                for h in ("hand_L_grip", "hand_R_grip"):
                    if p.has_anchor(h):
                        hx, hy = p.anchor(h)
                        if b[0] - 10 <= hx <= b[2] + 10 and top - 40 * s_ - 8 <= hy <= top + 6:
                            return False
        return True

    def legs_clear(self, p, legs):
        """Revision 4: no standing structure drawn in front of a person may cover their legs or feet
        (someone standing just behind a bench seemed to be stepping onto it)."""
        from . import compose as K
        ex = getattr(self, "exempt", ())
        for e in self.S.elements:
            if e["role"] in K.BACKGROUND_ROLES or e["id"] in K.BACKDROP_IDS or e["id"] in ex or not e.get("svg"):
                continue
            if e["z"] <= p.z:
                continue
            k = (e["id"], hash(e["svg"]))
            if k not in _MASKS:
                _MASKS[k] = K.alpha_mask(dict(e, kind="svg"), False)
                _THIN[k] = K.thin_part(_MASKS[k])
            if int((_MASKS[k] & legs).sum()) > K.LEGS_PX:
                return False
        return True

    def feet_free(self, X, Y, min_dx=60, min_dy=55):
        for p in self.assets.values():
            if p.m["variant"].get("airborne"):
                continue
            if abs(p.X - X) < min_dx * D.sz(Y) and abs(p.Y - Y) < min_dy:
                return False
        return True

    def spots(self, x_range=None, y_range=None, n=60, near=None, dist=None):
        """Candidate ground points: walkable, uncrowded, optionally near a point at a distance range (px)."""
        x0, x1 = x_range or (110, D.W - 110)
        y0, y1 = y_range or (self.S.horizon + 50, D.H - 12)
        if sw56("EDGE") != "O":
            # revision 50 (EDGE): no candidate lower than a figure may stand (the sampler prefers the front, and its first candidates,
            # 12 to 30 units from the picture's foot, were all refused: a waver then found no place in 42 layouts of 42)
            y1 = min(y1, EDGE50_Y - 8)
        out = []
        tries = 0
        while len(out) < n and tries < n * 30:
            tries += 1
            if near is not None and dist is not None:
                a = self.rng.uniform(0, 2 * math.pi)
                r = self.rng.uniform(*dist)
                X, Y = near[0] + math.cos(a) * r, near[1] + math.sin(a) * r * 0.35
            else:
                X, Y = self.rng.uniform(x0, x1), self.rng.uniform(y0, y1)
            if not (x0 <= X <= x1 and y0 <= Y <= y1):
                continue
            if not self.S.walkable(X, Y) or self.S.in_soft(X, Y):
                continue
            if not self.feet_free(X, Y):
                continue
            out.append((X, Y))
        # prefer open ground away from others (up to a point), toward the middle and front of the picture
        others = [(p.X, p.Y) for p in self.assets.values()]
        h0 = self.S.horizon + 50

        def pref(q):
            o = min([math.hypot(q[0] - a[0], (q[1] - a[1]) * 2.2) for a in others] or [400.0])
            centre = 1 - abs(q[0] - D.W / 2) / (D.W / 2)
            front = (q[1] - h0) / max(1.0, D.H - h0)
            return (min(o, 380) / 380) * 1.0 + 0.55 * centre + FRONT_BIAS.get(self.tier, 0.3) * front + self.rng.uniform(0, 0.45)
        out.sort(key=lambda q: -pref(q))
        return out

    def put(self, eid, v, X, Y, mirror=False, depth_y=None, role="scored", limit=0.12, ignore=(), check=True):
        p = self.placed(v, X, Y, mirror, depth_y, eid, role)
        if check and not self.fits(p.bbox(), ignore, limit):
            return None
        self.assets[eid] = p
        return p

    def try_put(self, eid, v, candidates, want_face=None, limit=0.12, ignore=(), accept=None):
        """Place v at the first candidate ground point that fits (and passes accept(p))."""
        for X, Y in candidates:
            mirror = False
            if want_face is not None:
                w = want_face(X, Y) if callable(want_face) else want_face
                mirror = self.mirror_for(v, w)
            p = self.placed(v, X, Y, mirror, None, eid)
            if not self.fits(p.bbox(), ignore, limit):
                continue
            if accept and not accept(p):
                continue
            if PLACEMENT_REV >= 14 and not self.lanes_ok(p):
                continue
            self.assets[eid] = p
            self.add_lanes(p)
            return p
        return None

    # ------------------------------------------------------------ v0.62: heads off the pond's front edge (the switch HEADEDGE)
    HEAD62_GAP = 6.0       # the open ground between a head and the edge
    HEAD62_WATER = 2.0     # and the open water (head_box reaches a little under the chin; at 6 no place in front of the water passes PONDFIG's share)

    HEAD62_EVENTS = ("ice_cream", "run", "feed_birds", "walk_dog", "carry_box", "carry_bag", "photo", "rain_coming", "picnic", "wave", "sitting_on_air")

    def heads_off62(self):
        """v0.62 (the switch HEADEDGE; vision/flaws_v061.md R2: a head across the front edge of the pond or of the fruit stall, pictures 60, 106,
        111, 117, 120, 122). "B": when the whole picture stands (compose.elements_of), a figure of HEAD62_EVENTS whose head lies across the edge is
        moved, with all that its event drew, by the shortest way (at most MOVE62 units) that brings the head clearly onto the grass or
        clearly onto the water and passes the tests of a place. Where no move passes, it stays. No number is drawn and nothing else of
        the picture moves. (Moved while the figures are placed, it sent those placed later to other places.) "O": no move."""
        if sw62("HEADEDGE") == "O" or self.setting_id not in ("park", "street") or getattr(self, "heads62", None) is self.ev_of:
            return
        import copy
        self.heads62 = self.ev_of           # (once a layout)
        moves = sorted(((dx, dy) for dx in range(-72, 73, 6) for dy in range(-68, 69, 2) if 0 < math.hypot(dx, dy) <= MOVE62), key=lambda q: math.hypot(*q))
        tries = [(self.head_edge62, moves)]
        if sw63("POND") != "O":
            tries = [(self.body_edge63, self.moves63())] + tries        # v0.63 (POND, below): the whole figure first, by a longer way
        for eid in list(self.assets):
            p = self.assets[eid]
            t = next((t for t in self.templates if t.ev == self.ev_of.get(eid)), None)
            if t is None or t.id not in self.HEAD62_EVENTS or not any(e_(p) for e_, _ in tries):
                continue
            own_a = {k: a for k, a in self.assets.items() if self.ev_of.get(k) == t.ev}
            own_s = {k: e for k, e in self.svgs.items() if self.ev_of.get(k) == t.ev}
            all_a, air, lanes = self.assets, self.airzones, self.lanes
            self.assets = {k: a for k, a in all_a.items() if k not in own_a}
            self.airzones = [z for z in air if not any(z == e.get("bbox") for e in own_s.values())]
            self.lanes = [z for z in lanes if z[1] is not t]
            self.exempt, self.placing = t.features(self.setting_id) | set(t.uses) | set(t.exclusive), t
            ign = tuple(own_s)
            fill = [e["bbox"] for e in self.svgs.values() if e["role"] == "filler" and e.get("bbox")]

            def moved(a, dx, dy):
                q = copy.copy(a)
                q.X, q.Y, q.depth_y, q.z = a.X + dx, a.Y + dy, a.depth_y + dy, a.z + dy
                return q

            lamp69 = sw69("PONDEND") != "O" and self.pond_end69(p)     # (v0.69, PONDEND: such a figure is not moved onto the lamp post)

            def ok(dx, dy, low):
                q = moved(p, dx, dy)
                if edge(q) or not (t.id == "picnic" or (self.S.walkable(q.X, q.Y) and not self.S.in_soft(q.X, q.Y) and self.feet_free(q.X, q.Y))):
                    return False
                if lamp69 and not self.setting_clear(q.bbox(), only=("lamp",)):
                    return False
                if t.id == "picnic" and abs(dx) + abs(dy) > 16:
                    return False            # (on the blanket, which stays)
                for a in own_a.values():
                    c = moved(a, dx, dy)
                    self.nudge62 = (c.X, c.Y)
                    if not self.fits(c.bbox(), ign, 0.15 if t.id == "picnic" else 0.12) or not self.lanes_ok(c):
                        return False
                    if a is not p and not self.S.walkable(c.X, c.Y):
                        return False
                    b = c.bbox()
                    if any(self.overlap((b[0], b[3] - 0.3 * (b[3] - b[1]), b[2], b[3]), z) > 0.02 for z in fill):
                        return False
                for k, e in own_s.items():
                    b = e.get("bbox")
                    if not b or not b[2] > b[0]:
                        continue
                    z = (b[0] + dx, b[1] + dy + (low if k.startswith("speedlines") else 0), b[2] + dx, b[3] + dy + (low if k.startswith("speedlines") else 0))
                    if not self.fits(z, ign, 0.06) and self.fits(b, ign, 0.06):
                        return False
                    if k.startswith("speedlines") and not self.setting_clear(z, only=("pond", "stall")):
                        return False
                return True
            gots = []
            for edge, moves in tries:
                if edge(p):
                    got = next(((dx, dy, low) for dx, dy in moves for low in ((0, 10, 20) if any(k.startswith("speedlines") for k in own_s) else (0,)) if ok(dx, dy, low)), None)
                    gots += [got] if got is not None else []
            self.assets, self.airzones, self.lanes, self.exempt, self.placing, self.nudge62 = all_a, air, lanes, (), None, None
            if not gots or not self.stands62():
                continue
            for got in gots:        # (v0.63, POND: where the whole figure's move is refused at the last tests, the head's)
                back = (dict(self.assets), {k: dict(e) for k, e in own_s.items()})
                dx, dy, low = got
                for k, a in own_a.items():
                    self.assets[k] = moved(a, dx, dy)
                for k, e in own_s.items():
                    l_ = dy + (low if k.startswith("speedlines") else 0)
                    b = e.get("bbox")
                    e["svg"] = f'<g transform="translate({dx} {l_})">{e["svg"]}</g>'
                    e["z"] += dy
                    if b:
                        e["bbox"] = (b[0] + dx, b[1] + l_, b[2] + dx, b[3] + l_)
                if self.stands62():
                    break
                self.assets = back[0]
                self.svgs.update(back[1])
                own_s = {k: self.svgs[k] for k in own_s}

    def stands62(self):
        """(HEADEDGE) Does the layout pass the last tests (planner.finalize: what is covered, legibility, grey)? A figure is moved only in a
        layout that passes them without the move, so that a layout that was refused is not taken now, and goes back where the moved layout
        would be refused."""
        from . import compose as K
        els = K.elements_of(self)
        stats = K.measure(self, els, self.mirror_scene)
        if any(e not in stats or stats[e]["occlusion"] > 0.20 for it in self.items for e in it["elements"]):
            return False
        return K.legibility(self, els, stats)[0] and (sw56("GREY") == "O" or K.grey_check(self, els, stats, self.mirror_scene)[0])

    def head_edge62(self, p):
        """(HEADEDGE) True where the head of a person on the ground lies across the pond's front edge (its sandy shore and the two lines of
        it), or across the front edge of the fruit stall's table. False for an event that has its place at the pond or the stall."""
        if not p.family.startswith("person.") or abs(p.Y - p.depth_y) > 30:
            return False        # (a runner is drawn off the ground, "airborne", and has a head like any other)
        ex, h, g = getattr(self, "exempt", ()), head_box(p), self.HEAD62_GAP
        A = self.S.anchors.get("pond")
        if A and "center" in A and "pond" not in ex and p.Y > A["center"][1]:
            (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
            d, m = 0.115 * ry, 0.03 * rx                # (draw.pond's shore: the water's own oval inside the pond's)
            sides = set()
            for i in range(7):
                x = h[0] + (h[2] - h[0]) * i / 6
                t = abs(x - cx) / rx
                if t >= 1.0:
                    continue
                arc = ry * (1 - t * t) ** 0.5
                u = abs(x - cx) / (rx - m)
                water = cy - d + (ry - d) * (1 - u * u) ** 0.5 if u < 1.0 else cy - 1e3
                if h[1] >= cy + arc + g:
                    sides.add("grass")
                elif h[3] <= water - self.HEAD62_WATER and h[1] >= cy - arc + g:
                    sides.add("water")
                elif h[3] <= cy - arc - g:
                    sides.add("behind")
                else:
                    return True
            if len(sides) > 1:
                return True
        st = next((e["bbox"] for e in self.S.elements if e["id"] == "stall" and e.get("bbox")), None) if "stall" not in ex else None
        if st is not None and p.Y > st[3]:
            s_ = (st[3] - st[1]) / 248.0                # (draw.fruit_stall: 152 units over a table top 96 above the ground)
            edge = st[3] - 66 * s_                      # the table's front edge
            if min(h[2], st[2] - 16 * s_) > max(h[0], st[0] + 16 * s_) and h[1] < edge + g and h[3] > edge - g:
                return True
        return False

    # ------------------------------------------------------------ v0.75: no fence gap hanging from a head (the switch SEAM)
    # (vision/flaws_v074.md R1, picture 103: the man in red who waves stands at the garden's fence with his head at the boards' tops. The gap
    #  between two boards has its top end behind his hair, comes out under the back of his head and runs down beside his neck to the shoulder,
    #  where a ponytail would hang. That picture's readers have called him a woman, or a person, in all twelve tests since v0.63, in ten
    #  the hair "tied back" or "in a ponytail"; v0.61's and v0.62's readers, a man with a moustache.) "B": when the whole picture stands
    #  (compose.elements_of), a person of HEAD62_EVENTS in the garden whose outline hides the top end of a gap of the fence and lets it out
    #  between eye level and the chest (gap_hang75) is moved side to side, with all that its event drew, by the shortest way (at most
    #  SEAM75_MOVE units) that clears it and passes heads_off62's tests of a place. Where no move passes, it stays. No number is drawn and
    #  nothing else of the picture moves. "O": no move.
    SEAM75_MOVE = 40
    SEAM75_GAPS = tuple(354 + 46 * k for k in range(24))     # settings.build_garden: boards every 46 units from 310, 44 wide (none in the gate)
    SEAM75_RAILS = ((480, 496), (565, 581))
    SEAM75_BAND = (-1, 3)       # the columns tried, from the gap's left side: the gap (2 units) and one unit of the boards' outline either side
    #                             (the outline's outer unit lies against the figure's own outline and reads as part of it; band_try.py)
    _MASK75 = {}

    def gap_hang75(self, p):
        """(SEAM) True where a person on the garden's lawn hides with its outline the top end of a gap of the fence (the gap's first row below
        the boards' shoulders, or under the flat rail of FENCETOP) and the gap comes out from under the outline first between eye level and
        the chest anchor, so that it seems to hang from the head. The outline is the figure's library mask at its scene size. Every column of
        the dark line a gap draws but its outer edges is tried (SEAM75_BAND): one column that hangs is enough."""
        if (self.setting_id != "garden" or not p.family.startswith("person.") or getattr(p, "rot", None) or p.depth_y <= 615
                or not p.has_anchor("chest")):
            return False
        import numpy as np
        from PIL import Image
        mk = self._MASK75.get(p.v)
        if mk is None:
            mk = np.asarray(Image.open(__import__("os").path.join(p.lib.lib_dir, p.m["files"]["mask"]["path"])).convert("L")) > 127
            self._MASK75[p.v] = mk
        y0 = 452 if self.S.anchors.get("fence_flat62") else 441
        ey, cy = p.eye_mid()[1], p.anchor("chest")[1]

        def covered(x, y):
            u, v = int(round(p.gx + (x - p.X) / (p.s * p.k))), int(round(p.gy + (y - p.Y) / p.k))
            return 0 <= v < mk.shape[0] and 0 <= u < mk.shape[1] and bool(mk[v, u])

        b = p.bbox()
        for g in self.SEAM75_GAPS:
            for c in range(g + self.SEAM75_BAND[0], g + self.SEAM75_BAND[1]):
                if not b[0] <= c <= b[2] or not covered(c, y0):
                    continue
                y = y0
                while y <= 615 and (covered(c, y) or any(a <= y <= z for a, z in self.SEAM75_RAILS)):
                    y += 1
                if ey <= y <= cy:
                    return True
        return False

    def seams75(self):
        """(SEAM) Move a person whose outline hides a gap's top end and lets the gap hang from its head (gap_hang75), as heads_off62 moves
        one: side to side only, the shortest way first, its event's things with it; the layout must pass the last tests (stands62) before
        and after. Once a layout."""
        if sw75("SEAM") == "O" or self.setting_id != "garden" or getattr(self, "seams75_done", None) is self.ev_of:
            return
        import copy
        self.seams75_done = self.ev_of
        moves = sorted((dx for dx in range(-self.SEAM75_MOVE, self.SEAM75_MOVE + 1, 2) if dx), key=lambda d: (abs(d), d))
        for eid in list(self.assets):
            p = self.assets[eid]
            t = next((t for t in self.templates if t.ev == self.ev_of.get(eid)), None)
            if t is None or t.id not in self.HEAD62_EVENTS or not self.gap_hang75(p):
                continue
            own_a = {k: a for k, a in self.assets.items() if self.ev_of.get(k) == t.ev}
            own_s = {k: e for k, e in self.svgs.items() if self.ev_of.get(k) == t.ev}
            all_a, air, lanes = self.assets, self.airzones, self.lanes
            self.assets = {k: a for k, a in all_a.items() if k not in own_a}
            # (the zones the figure already stands in are not held against its move: the room its own event keeps round it, as the wave's)
            b0 = [a.bbox() for a in own_a.values()]
            self.airzones = [z for z in air if not any(z == e.get("bbox") for e in own_s.values())
                             and not any(min(b[2], z[2]) > max(b[0], z[0]) and min(b[3], z[3]) > max(b[1], z[1]) for b in b0)]
            self.lanes = [z for z in lanes if z[1] is not t]
            self.exempt, self.placing = t.features(self.setting_id) | set(t.uses) | set(t.exclusive), t
            ign = tuple(own_s)
            fill = [e["bbox"] for e in self.svgs.values() if e["role"] == "filler" and e.get("bbox")]

            def moved(a, dx):
                q = copy.copy(a)
                q.X = a.X + dx
                return q

            def ok(dx):
                q = moved(p, dx)
                if self.gap_hang75(q) or not (t.id == "picnic" or (self.S.walkable(q.X, q.Y) and not self.S.in_soft(q.X, q.Y) and self.feet_free(q.X, q.Y))):
                    return False
                if t.id == "picnic" and abs(dx) > 16:
                    return False            # (on the blanket, which stays)
                for a in own_a.values():
                    c = moved(a, dx)
                    self.nudge62 = (c.X, c.Y)
                    if not self.fits(c.bbox(), ign, 0.15 if t.id == "picnic" else 0.12) or not self.lanes_ok(c):
                        return False
                    if a is not p and not self.S.walkable(c.X, c.Y):
                        return False
                    b = c.bbox()
                    if any(self.overlap((b[0], b[3] - 0.3 * (b[3] - b[1]), b[2], b[3]), z) > 0.02 for z in fill):
                        return False
                for k, e in own_s.items():
                    b = e.get("bbox")
                    if not b or not b[2] > b[0]:
                        continue
                    z = (b[0] + dx, b[1], b[2] + dx, b[3])
                    if not self.fits(z, ign, 0.06) and self.fits(b, ign, 0.06):
                        return False
                return True
            got = next((dx for dx in moves if ok(dx)), None)
            self.assets, self.airzones, self.lanes, self.exempt, self.placing, self.nudge62 = all_a, air, lanes, (), None, None
            self.seam75_log = getattr(self, "seam75_log", []) + [(eid, got)]
            if got is None or not self.stands62():
                continue
            back = (dict(self.assets), {k: dict(e) for k, e in own_s.items()})
            for k, a in own_a.items():
                self.assets[k] = moved(a, got)
            for k, e in own_s.items():
                b = e.get("bbox")
                e["svg"] = f'<g transform="translate({got} 0)">{e["svg"]}</g>'
                if b:
                    e["bbox"] = (b[0] + got, b[1], b[2] + got, b[3])
            if not self.stands62():
                self.assets = back[0]
                self.svgs.update(back[1])
                self.seam75_log[-1] = (eid, "refused at the last tests")

    # ------------------------------------------------------------ v0.63: whole figures off the pond's front edge (the switch POND)
    # (vision/flaws_v062.md R1: a figure overlaps the pond's front edge, v0.62's pictures 48, 59, 68, 69, 71, 84, 97, 120, and the stall in 111.
    #  HEADEDGE moved heads off the edge and left the body across it: "The old woman overlaps the edge of the pond. She is in front of it,
    #  not in it.", "The man with the bag overlaps the pond's front edge with his head and shoulders.", 69 and 97.) "B": heads_off62 moves a
    #  figure whose box lies across the edge, by the shortest way (at most MOVE63 side to side and in depth) that sets the whole box clearly
    #  in front of the edge or clearly away from the pond. A grown figure is taller than the ground in front of the pond is deep, so it goes
    #  to the side. "O": heads_off62's test of the head and its way.
    POND63_GAP = 8.0       # the open ground between a figure's box and the pond's outline, or the stall table's front edge
    # v0.69 (the switch PONDEND of sw69; vision/flaws_v068.md R5, pictures 92 and 101: a man eating an ice cream stands beside the pond's right
    # end, his feet at the pond's own depth and his box 11 and 23 units from its outline: "it is not completely clear whether his feet are on
    # the grass beside the pond or right on its rim", "right at the edge of the pond's far rim"). "B": body_edge63 also holds a person on the
    # ground whose ground line lies within the pond's depth (its outline's top to its bottom) and whose feet (the box's lowest strip, from
    # 12 units over the ground line down) come nearer than POND69_SIDE to any point of the outline (pond_end69): heads_off62 then moves the
    # figure, with what its event drew, by the shortest way that clears it (MOVE63), and for such a figure no move that sets its box on the
    # lamp post (at the pond's end in the park: the first move offered in picture 92 stood the man against it). "O": POND63_GAP alone.
    POND69_SIDE = float(__import__("os").environ.get("TPDB_POND69_SIDE", "48"))
    MOVE63 = (420, 70)     # how far a figure may be moved, side to side and in depth (from the middle of the pond to past its end)

    def moves63(self):
        """(POND) The moves heads_off62 tries, the shortest first."""
        mx, my = self.MOVE63
        return sorted(((dx, dy) for dx in range(-mx, mx + 1, 6) for dy in range(-my, my + 1, 2) if (dx, dy) != (0, 0)), key=lambda q: math.hypot(*q))

    def pond_end69(self, p):
        """(PONDEND) True where a person on the ground stands within the pond's depth with its feet nearer than POND69_SIDE to the pond's
        outline (with its sandy shore). False for an event that has its place at the pond, and for a person off the ground."""
        A = self.S.anchors.get("pond")
        if not (A and "center" in A) or "pond" in getattr(self, "exempt", ()) or not p.family.startswith("person.") or abs(p.Y - p.depth_y) > 30:
            return False
        (cx, cy), rx, ry = A["center"], A["rx"], A["ry"]
        if abs(p.Y - cy) >= ry:
            return False
        b = p.bbox()
        f0, f1 = min(p.Y - 12, b[3]), b[3]
        for i in range(360):
            a = math.radians(i)
            x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
            dx = max(b[0] - x, 0.0, x - b[2])
            dy = max(f0 - y, 0.0, y - f1)
            if dx * dx + dy * dy < self.POND69_SIDE ** 2:
                return True
        return False

    def body_edge63(self, p):
        """(POND) True where the box of a person on the ground meets the pond's outline (with its sandy shore) widened by POND63_GAP, or
        lies across the front edge of the fruit stall's table. False for an event that has its place at the pond or the stall."""
        if not p.family.startswith("person.") or abs(p.Y - p.depth_y) > 30:
            return False        # (as head_edge62)
        ex, b, g = getattr(self, "exempt", ()), p.bbox(), self.POND63_GAP
        A = self.S.anchors.get("pond")
        if A and "center" in A and "pond" not in ex:
            (cx, cy), rx, ry = A["center"], A["rx"] + g, A["ry"] + g
            for x in [b[0] + (b[2] - b[0]) * i / 12 for i in range(13)] + [min(max(cx, b[0]), b[2])]:
                t = abs(x - cx) / rx
                if t < 1.0 and b[1] < cy + ry * (1 - t * t) ** 0.5 and b[3] > cy - ry * (1 - t * t) ** 0.5:
                    return True
            if sw69("PONDEND") != "O" and self.pond_end69(p):
                return True         # v0.69 (PONDEND, at POND69_SIDE): at the pond's own depth, its feet well clear of the outline
        st = next((e["bbox"] for e in self.S.elements if e["id"] == "stall" and e.get("bbox")), None) if "stall" not in ex else None
        if st is not None and p.Y > st[3]:
            s_ = (st[3] - st[1]) / 248.0                # (as head_edge62)
            edge = st[3] - 66 * s_
            if min(b[2], st[2] - 16 * s_) > max(b[0], st[0] + 16 * s_) and b[1] < edge + g:
                return True
        return False

    # ------------------------------------------------------------ v0.63: the trees lean with the wind that takes the hat (the switch WINDTREE)
    # (vision/flaws_v062.md R4: wind that moves the hat but not the trees or the clothes, v0.62's pictures 32, 41, 69, 97.) "B": when the whole
    # picture stands, the setting's trees ("tree", "tree_small") lean a little the way the hat flies (templates.WindyHat sets wind63): each is
    # sheared about the foot of its trunk, its top WINDTREE63_TAN of its height downwind, with the leaves the gust strips off it. A tree that
    # something is drawn on (a bird on its branch, a thing caught in it, autumn leaves) stays upright, and so does a tree whose lean the
    # picture's last tests refuse. No line is added. "O": upright.
    WINDTREE63_TAN = float(__import__("os").environ.get("TPDB_WINDTREE63_TAN", "0.06"))

    def lean63(self):
        want = getattr(self, "wind63", None)
        if not want or sw63("WINDTREE") == "O" or getattr(self, "lean63_of", None) is self.ev_of:
            return
        self.lean63_of = self.ev_of         # (once a layout)
        if not any(t.id == "windy_hat" for t in self.templates) or not any(k.startswith("flyinghat") for k in self.svgs):
            return
        k_ = self.WINDTREE63_TAN
        for e in self.S.elements:
            if e["id"] not in ("tree", "tree_small") or not e.get("svg") or not e.get("bbox"):
                continue
            tb, z = e["bbox"], e["z"]
            on = [k for k, q in list(self.svgs.items()) + [(k, {"z": a.z, "bbox": a.bbox()}) for k, a in self.assets.items()]
                  if z < q["z"] <= z + 1.0 and q.get("bbox") and not k.startswith("treegust")
                  and min(tb[2], q["bbox"][2]) > max(tb[0], q["bbox"][0]) and min(tb[3], q["bbox"][3]) > max(tb[1], q["bbox"][1])]
            if on or getattr(self, "autumn41", False):
                continue
            m = f'matrix(1 0 {-want * k_:.4f} 1 {want * k_ * tb[3]:.2f} 0)'
            gust = [q for k, q in self.svgs.items() if k.startswith("treegust") and e["id"] == "tree"]
            back = (e["svg"], [q["svg"] for q in gust])
            e["svg"] = f'<g transform="{m}">{e["svg"]}</g>'
            for q in gust:
                q["svg"] = f'<g transform="{m}">{q["svg"]}</g>'
            if not self.stands62():
                e["svg"] = back[0]
                for q, s_ in zip(gust, back[1]):
                    q["svg"] = s_

    def svg(self, eid, label, svg, z, bbox, role="scored"):
        self.svgs[eid] = {"id": eid, "label": label, "svg": svg, "z": z, "bbox": bbox, "role": role, "kind": "svg"}
        return eid

    def remove(self, *eids):
        for e in eids:
            self.assets.pop(e, None)
            self.svgs.pop(e, None)

    # ------------------------------------------------------------ items
    def item(self, kind, text, accepted, key, elements, animate=False, chain=0, cues=None, effect=None, domain=None, template=None, event=None):
        it = {"id": f"i{len(self.items) + 1:02d}", "type": kind, "text": text, "accepted": accepted, "key": key,
              "elements": list(elements), "animate": bool(animate), "chain": chain, "cues": list(cues or []),
              "effect": list(effect or []), "domain": domain, "template": template, "event": event}
        self.items.append(it)
        return it

    def gaze_ok(self, p, box):
        ok, why = looks_at(p, box)
        return ok
