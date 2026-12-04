# Digest: play tally (v0.63 bench)

Source: tpdb_work/v063/bench/tally_play.txt, 31 blocks.
- Arm S: 7 readings (v0.62's screen; the readers are not named or numbered).
- Arm O: 12 readings (readers 1, 2, 4, 5, 7, 11, 14, 16, 19, 20, 21, 23).
- Arm B: 12 readings (readers 3, 6, 8, 9, 10, 12, 13, 15, 17, 18, 22, 24).
- There is no arm C. Each O and B reader has exactly one reading, so no per-reader split is needed.
- No reader's own file was opened, because every block had enough for the counts.

Which pictures each question covers:
- Watering (question 1): T3_garden_s23007, T3_garden_s23054, T3_garden_s24045. That is S 3, O 6, B 6 readings. Readers report water going up in s23007 and s23054, and water falling in s24045.
- Tree on open grass (question 2): T1_playground_s6141, T3_playground_s23712, T3_park_s23075, T3_park_s25027. That is S 4, O 6, B 6 readings. In the three gardens the tree stands behind the fence or house, and no reading of a garden says anything about a trunk.
- Free-standing ladder (question 3): T3_park_s23075, T3_park_s25027. That is S 2, O 2, B 2 readings. Slide ladders appear in both playgrounds: S 2, O 4, B 4 readings.

## Table (count / readings it is out of)

| Question | S | O | B |
|---|---|---|---|
| 1a. Can named as a "watering can" | 3/3 | 6/6 | 6/6 |
| 1b. Can called hidden by the arm, cut, odd in shape, or odd against the arm or hand | 3/3 | 0/6 | 0/6 |
| 1b, extra: spout shape, or where the spout meets the water, called odd or unclear | 0/3 | 1/6 | 2/6 |
| 1b, extra: spout said to overlap or pass behind flowers | 2/3 | 0/6 | 0/6 |
| 1c. Water read as going up | 2/3 | 4/6 | 4/6 |
| 1c. Watering read plainly (no other idea anywhere in the reading) | 1/3 | 2/6 | 2/6 |
| 1c, plain among readings with water going up | 0/2 | 0/4 | 0/4 |
| 1c, plain among readings with water falling | 1/1 | 2/2 | 2/2 |
| 1c, other idea for the water going up: hose, tube or jet | 2/2 | 1/4 | 2/4 |
| 1c, other idea for the water going up: drawn the wrong way round, or a drawing mistake | 0/2 | 3/4 | 0/4 |
| 1c, other idea for the water going up: water falling from above into the can | 0/2 | 0/4 | 2/4 |
| 2. Trunk foot called flat, cut or odd, or tree said to stand oddly (trees on open grass) | 2/4 | 0/6 | 0/6 |
| 2. The same, over all readings that have a tree | 2/7 | 0/12 | 0/12 |
| 3. Free-standing ladder: rungs said to reach past its sides | 2/2 | 0/2 | 0/2 |
| 3. Free-standing ladder: other oddness in its drawing (not what it leans on) | 1/2 | 0/2 | 0/2 |
| 3. Slide ladder called odd | 0/2 | 0/4 | 0/4 |
| 4. A person's other arm or hand called hidden or hard to see | 4/7 | 0/12 | 0/12 |

Notes:
- Question 3: every reading of the two park pictures calls the ladder unsupported or impossible (S 2/2, O 2/2, B 2/2). That is about what it leans on, so it is not counted above.
- Question 4: apart from the things already under questions 1 to 3, no other thing is called odd by two or more readings in one arm.

## Quotes

### 1b. Can hidden by the arm, or odd against the hand
- T3_garden_s23007 (pic_98), S, v0.62 reader: "The woman's handle hand: it is partly hidden by the can, so how she grips the can is not fully clear."
- T3_garden_s23054 (pic_121), S, v0.62 reader: "The watering can is partly hidden by her arm and the flower bed, so its shape is hard to see."
- T3_garden_s24045 (pic_110), S, v0.62 reader: "The watering can is partly hidden by the man's arm and body, so its shape is hard to read at first."

### 1b, extra: spout shape, or where the spout meets the water
- T3_garden_s23054 (pic_057), O, reader 20: "The spout is very long and thin and its tip sits low among the flower stems."
- T3_garden_s23054 (pic_062), B, reader 8: "The join between the spout and the stream looks odd."
- T3_garden_s24045 (pic_004), B, reader 6: "though it starts a little below the spout tip."

### 1b, extra: spout and flowers
- T3_garden_s23007 (pic_98), S, v0.62 reader: "The end of the spout overlaps the orange and yellow flowers on the right of the bed."
- T3_garden_s24045 (pic_110), S, v0.62 reader: "The can's spout passes just behind or beside a yellow flower."

### 1c. Water going up
- T3_garden_s23007 (pic_98), S, v0.62 reader: "it comes out of the spout and curves upward into the air"
- T3_garden_s23054 (pic_121), S, v0.62 reader: "it comes out of the spout and curves upward into the air, instead of falling down onto the soil."
- T3_garden_s23007 (pic_134), O, reader 1: "it rises from the can's spout in a curved arc up into the air"
- T3_garden_s23007 (pic_136), O, reader 16: "it curves up out of the spout into the air, higher than her shoulders"
- T3_garden_s23054 (pic_186), O, reader 4: "a stream of water curves upwards from the spout into the air above the flowers"
- T3_garden_s23054 (pic_057), O, reader 20: "it shoots in an arc upward from the spout tip"
- T3_garden_s23007 (pic_042), B, reader 3: "the stream of water from the spout curves upward into the air"
- T3_garden_s23007 (pic_111), B, reader 15: "the water from the can's spout goes upward in a curved stream toward the sky"
- T3_garden_s23054 (pic_062), B, reader 8: "a thin blue stream comes out of the spout and curves upward over the flowers"
- T3_garden_s23054 (pic_085), B, reader 18: "The water comes out of the can in a curved arc that goes upward"

### 1c. Other ideas offered (why these readings are not plain)
- T3_garden_s23007 (pic_98), S, v0.62 reader (hose or tube): "A quick look could also take it for a hose or a thin blue tube"
- T3_garden_s23054 (pic_121), S, v0.62 reader (hose or jet): "It could be read as a hose-like jet or fountain"
- T3_garden_s23007 (pic_134), O, reader 1 (wrong way round): "meant to be water pouring onto the flowers but drawn the wrong way round."
- T3_garden_s23007 (pic_136), O, reader 16 (drawing mistake): "(b) a drawing mistake where the stream was meant to pour down onto the flowers."
- T3_garden_s23054 (pic_186), O, reader 4 (hose or jet): "meant to be a jet of water being sprayed up and falling onto the flowers (like from a hose)"
- T3_garden_s23054 (pic_057), O, reader 20 (wrong way round): "Reading 2: the curved blue line is meant to show the can's spray and was drawn the wrong way round."
- T3_garden_s23007 (pic_042), B, reader 3 (falling from above): "reading 2, water is falling from above into or past the can."
- T3_garden_s23007 (pic_111), B, reader 15 (falling from above): "An alternative reading is that water is falling from above into the spout"
- T3_garden_s23054 (pic_062), B, reader 8 (tube or hose): "Reading 2: it is a thin blue tube or hose coming out of the spout rather than water."
- T3_garden_s23054 (pic_085), B, reader 18 (hose or sprinkler): "It could be read as a hose or sprinkler spray, but no hose is visible"

Plain readings (all of T3_garden_s24045, with water falling):
- S: pic_110.
- O: reader 2 (pic_029) and reader 19 (pic_070).
- B: reader 6 (pic_004) and reader 17 (pic_189).

### 2. Trunk foot
- T1_playground_s6141 (pic_65), S, v0.62 reader: "The tree trunk ends in a flat base on the grass, so it looks a bit like it is standing on top of the ground."
- T3_playground_s23712 (pic_88), S, v0.62 reader: "The tree trunk ends in a flat edge on the grass, so it looks placed on top of the ground."

### 3. Ladder
- T3_park_s23075 (pic_70), S, v0.62 reader (rungs past the sides): "The ladder's rungs stick out a little past the side rails"
- T3_park_s25027 (pic_13), S, v0.62 reader (rungs past the sides): "The ladder's rungs stick out a little past its sides."
- T3_park_s23075 (pic_70), S, v0.62 reader (other drawing oddness): "The sides of the ladder get closer together toward the top"

### 4. A person's other arm or hand hidden
- T3_garden_s23007 (pic_98), S, v0.62 reader: "A small bit of skin colour shows behind the can by her leg. It may be her other hand."
- T3_garden_s23054 (pic_121), S, v0.62 reader: "Only one of her arms is clear."
- T3_garden_s24045 (pic_110), S, v0.62 reader: "The man's other arm is mostly hidden, perhaps held behind his back."
- T1_playground_s6141 (pic_65), S, v0.62 reader: "The girl's other hand is hard to see."

## Unsure cases
- T3_garden_s23007 (pic_98), S: counted under 1b as odd against the hand. It is the hand that is hidden by the can, not the can that is hidden by the arm. If only "hidden by the arm" counts, S is 2/3. Quote: "The woman's handle hand: it is partly hidden by the can, so how she grips the can is not fully clear."
- T3_garden_s24045 (pic_189), B, reader 17: this is about size, not shape or the hand, so it is not counted under 1b. The reading is still counted as plain under 1c. Quote: "The watering can looks a little small for the man, but it is clearly a watering can in use."
- T3_garden_s24045 (pic_110), S: this names no other idea, so the reading is counted as plain under 1c. Quote: "so its shape is hard to read at first"
- T3_garden_s23054 (pic_057), O, reader 20: counted as a spout-shape remark. The same note may be about the water rather than the can. Quote: "It is hard to tell exactly where the can ends and the water begins."
- T3_garden_s24045 (pic_004), B, reader 6: counted under the 1b extra row about where the spout meets the water. The reading is still counted as plain under 1c, since it offers no other idea. Quote: "It reads clearly as water from the can, though it starts a little below the spout tip."
- T3_park_s23075 (pic_177), B, reader 13: this is about the shadow or where the ladder stands, not its drawing, so it is not counted under 3. Quote: "The ladder has only a small shadow at its base"
- Question 4: the four S remarks say "hidden" or "hard to see", not "odd". They are counted because each flags the drawing as unclear.
- T3_playground_s23712 (pic_88), S: this is the same kind of remark as the trunk, but about the sandcastle, and only one reading makes it, so it is not counted. Quote: "The sandcastle's base has a flat bottom edge, so it looks a little like a cut-out standing on the sand."
