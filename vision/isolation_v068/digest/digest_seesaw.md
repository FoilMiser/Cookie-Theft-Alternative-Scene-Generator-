# Seesaw digest (v0.68 bench)

Source: `tpdb_work/v068/bench/tally_seesaw.txt`. 20 readings of 5 pictures. Arm P has 5 readings, one v0.67-screen reading per picture. Arm S has 15 readings, three fresh readings per picture. No image was opened.

The tally is an extract. It leaves out sentences that have no seesaw words, for example "Nothing looks clearly wrong.". So I checked each of the 20 readers' own files (P: `vision/v067/desc_pic_{27,100,105,10,31}.md`; S: `vision/isolation_v068/bench/desc_<pic>.md`) for sentences missing from the tally. Two of those sentences bear on a count: P pic_100 and P pic_10 both end their free description with "Nothing looks clearly wrong.", and that sentence is part of what puts them in (d). No other left-out sentence changes a count.

How the rules were applied:
- **Stuck statement**: the girl, or her end of the seesaw, is said to be stuck, unable to get or come down, kept or held up, or stranded.
- **Hedge**: seems, may, might, perhaps, could, likely. I also treated "looks", "looks like" and "as if" as hedges (see unsure case U1).
- **Plain (a)**: there is an unhedged stuck statement in F or I, and no sentence anywhere in the reading offers ordinary play or "nothing wrong" as another idea. Two kinds of two-way line were not treated as "another idea":
  - lines that only give a second reading of the girl's face (scared, or just surprised); see U5;
  - lines about the man's intent (a game, or unaware) where both options keep her up; see U6.
- A sentence that offers ordinary play next to stuck puts the reading in both (b) and (d), as the Q1 rule says. Those lines are listed under "Taken back and two-way lines".

## 1. Table (question by arm)

| Question | Arm P (n = 5) | Arm S (n = 15) |
|---|---|---|
| 1(a) girl stuck/kept up, said plainly | 1 / 5 | 4 / 15 |
| 1(b) stuck, but hedged, only in U, or not plain: total | 1 / 5 | 10 / 15 |
| ... of which also counted (d): ordinary play offered next to stuck | 0 / 5 | 7 / 15 |
| ... of which (b) only | 1 / 5 | 3 / 15 |
| 1(d) ordinary, nothing wrong: total | 3 / 5 | 8 / 15 |
| ... of which (d) only (no stuck statement anywhere) | 3 / 5 | 1 / 15 |
| 1(e) seesaw or girl not named | 0 / 5 | 0 / 15 |
| check: a + b only + (b and d) + d only + e | 1+1+0+3+0 = 5 | 4+3+7+1+0 = 15 |
| aid: any stuck statement anywhere (any section, hedged or not) | 2 / 5 | 14 / 15 |
| aid: an unhedged stuck statement in F or I | 1 / 5 | 9 / 15 |
| 2(c) man's weight (heavy, bigger, his end down) given as the reason, any part | 3 / 5 | 14 / 15 |
| 3 girl's face or feeling named (any word) | 5 / 5 | 15 / 15 |
| ... named in F or I (not only in U) | 2 / 5 | 15 / 15 |
| ... worried / anxious / uneasy | 5 / 5 | 15 / 15 |
| ... surprised / startled | 5 / 5 | 14 / 15 |
| ... frightened / scared / fear | 1 / 5 (U only) | 12 / 15 (all U only) |
| ... unhappy / sad / upset | 1 / 5 | 1 / 15 |
| ... excited (offered as the other reading) | 0 / 5 | 4 / 15 (U) |
| ... neutral (offered as the other reading) | 3 / 5 (U) | 1 / 15 (U) |
| ... happy | 0 / 5 | 0 / 15 (one says "It is not clearly happy.") |
| 4 any other thing called odd | 2 / 5 | 7 / 15 |
| ... of which about the seesaw pair | 0 / 5 | 7 / 15 |
| ... of which elsewhere in the picture | 2 / 5 | 0 / 15 |

## 2. Counts by picture

### Q1 class
| Picture | P (one reading) | S (a) | S (b) only | S (b and d) | S (d) only | S (e) |
|---|---|---|---|---|---|---|
| T3_playground_s23040 | (a) pic_27 | 1 (r35) | 2 (r15, r26) | 0 | 0 | 0 |
| T3_playground_s23041 | (d) pic_100 | 1 (r9) | 0 | 1 (r31) | 1 (r20) | 0 |
| T3_playground_s23716 | (d) pic_105 | 0 | 0 | 3 (r13, r24, r33) | 0 | 0 |
| T3_playground_s23717 | (d) pic_10 | 1 (r29) | 0 | 2 (r6, r18) | 0 | 0 |
| T3_playground_s23747 | (b) pic_31 | 1 (r27) | 1 (r16) | 1 (r36) | 0 | 0 |
| Total | a1 b1 d3 | 4 | 3 | 7 | 1 | 0 |

### Q2 (c) weight as the reason (where)
| Picture | P | S |
|---|---|---|
| s23040 | yes, pic_27 (F) | 3/3: r15 (F, U), r26 (F, U), r35 (F) |
| s23041 | no, pic_100 | 2/3: r9 (F), r31 (F, U); r20 no (unsure U9) |
| s23716 | no, pic_105 | 3/3: r13 (F), r24 (F, U), r33 (F, U) |
| s23717 | yes, pic_10 (F) | 3/3: r6 (F, U), r18 (F, U), r29 (F, U) |
| s23747 | yes, pic_31 (F, U) | 3/3: r16 (F), r27 (F, U), r36 (F, U) |
| Total | 3/5 | 14/15 |

### Q3 face or feeling (words used)
| Picture | P | S |
|---|---|---|
| s23040 | pic_27: F worried, unhappy; U worried/stuck, or mild surprise | r15: worried, unhappy, sad; U frightened or puzzled. r26: worried, surprised; U frightened or surprised. r35: worried, startled; U fear or surprise/excitement; uneasy |
| s23041 | pic_100: U only: slightly worried, surprised, or neutral | r9: startled, worried, uneasy; U mild fear or surprise/excitement. r20: worried, surprised, startled; U fear or surprise. r31: worried, surprised; U scared or surprised/concentrating; mild worry |
| s23716 | pic_105: U only: slightly worried/surprised, or neutral | r13: worried, surprised; U frightened or surprised. r24: worried, surprised; U worried/frightened or surprised. r33: worried, surprised; U worried/stuck or surprised/chatting |
| s23717 | pic_10: U only: anxious, surprised, or neutral (taken back) | r6: surprised, worried; U surprise, worry, or neutral. r18: worried, surprised; U worried face. r29: surprised, worried; U scared or surprised and excited |
| s23747 | pic_31: F surprised, worried; U fear or surprise | r16: worried, surprised; U frightened or surprised/curious. r27: surprised, worried; U scared, uneasy, or surprised/curious; not clearly happy. r36: surprised, worried; U scared/worried or surprised/excited |
| Total named | 5/5 (F or I: 2) | 15/15 (F or I: 15) |

### Q4 other thing called odd
| Picture | P | S |
|---|---|---|
| s23040 | 0 | 2/3: r26 (adult on a child's seesaw), r35 (overlap at handle) |
| s23041 | 1: pic_100 (slide child, not the seesaw) | 0/3 |
| s23716 | 1: pic_105 (empty centre, not the seesaw) | 1/3: r24 (girl could look perched above seat) |
| s23717 | 0 | 3/3: r6 (adult on a child's seesaw; awkward or unfair), r18 (mismatched pairing), r29 (adult on a small seesaw) |
| s23747 | 0 | 1/3: r27 (lopsided or unfair) |
| Total | 2/5 (0 about the seesaw) | 7/15 (7 about the seesaw) |

## 3. Quotes

### Q1: the sentence each class rests on
- s23040 | P | pic_27 | (a) | "On the high end, a small girl with dark hair in a pink outfit is stuck up in the air, her feet dangling; she looks worried or unhappy, because the heavy man keeps his side down and she cannot come back down."
- s23041 | P | pic_100 | (d) | "Nothing looks clearly wrong." (reader's file; not in the tally)
- s23716 | P | pic_105 | (d) | "Nothing looks wrong or about to happen beyond the seesaw going up and down."
- s23717 | P | pic_10 | (d) | "The girl sits on the raised end up in the air and the old man sits on the low end, which is down on the ground; that makes sense since he is heavier." + "Nothing looks clearly wrong." (reader's file; not in the tally)
- s23747 | P | pic_31 | (b) | "The man's end is down on the ground and the girl's end is up in the air; she looks a bit surprised or worried, perhaps stuck up there because he is heavier."
- s23040 | S | r15 pic_227 | (b) | "Because the man is much heavier, the girl seems stuck at the top and cannot come down."
- s23040 | S | r26 pic_061 | (b) | "Because the man is much heavier and his end is down on the ground, the girl seems stuck up in the air, and the man is looking toward her."
- s23040 | S | r35 pic_099 | (a) | "The seesaw is tipped well down on the man's side, as you would expect with a heavy adult and a small child, so the girl is stuck up high."
- s23041 | S | r9 pic_008 | (a) | "The seesaw is tipped heavily toward the man, so the girl is held up in the air." and "Nothing looks dangerous or impossible; the main imbalance is that the adult's weight keeps the girl stuck up in the air on the seesaw."
- s23041 | S | r20 pic_053 | (d) | "The seesaw tilts the way you would expect with an adult on one end and a small child on the other."
- s23041 | S | r31 pic_003 | (b and d) | "Because the man is much heavier, the seesaw is stuck tilted with her end up and his end down." + two-way line T7
- s23716 | S | r13 pic_154 | (b and d) | "Because he is much heavier, the seesaw is stuck with her end up, and she cannot get down or make it go up and down." + line T6
- s23716 | S | r24 pic_137 | (b and d) | "Because he is so much heavier, the seesaw is tipped fully down on his side, and the girl looks stuck up in the air." + line T1
- s23716 | S | r33 pic_037 | (b and d) | "Because the man is much heavier, his end is pressed down to the ground and the girl is stuck up high; she looks a little worried or surprised, with her mouth open, and they are looking towards each other." + line T2
- s23717 | S | r6 pic_195 | (b and d) | "The man's end is pressed right down to the ground while the girl's end is high in the air, so she is stuck up at the top with her feet dangling; her mouth is a small "o", which looks surprised or worried." + line T8
- s23717 | S | r18 pic_216 | (b and d) | "In the front left, a small girl in a pink outfit and an older man are on a red seesaw facing each other: the man, who is much bigger and heavier, sits on the low right end with his feet on the ground, so the girl's end is stuck high up in the air with her feet dangling." + line T3
- s23717 | S | r29 pic_226 | (a) | "Because he is much heavier, the girl is stuck up in the air with her feet dangling."
- s23747 | S | r16 pic_131 | (b) | "Because the man is much heavier, his end is down on the ground and the girl's end is lifted high in the air, with her legs dangling; she looks a little worried or surprised, as if she is stuck up there."
- s23747 | S | r27 pic_046 | (a) | "The old man sits on the low right-hand end with his feet on the ground and his end resting on the grass, so the little girl's end is stuck high up in the air."
- s23747 | S | r36 pic_231 | (b and d) | "Because the man is much heavier, it looks as if the seesaw is stuck with her up in the air unless he pushes off." + line T9

### Q2 (c): the weight words, and where they are
- s23040 | P | pic_27 | F | "because the heavy man keeps his side down and she cannot come back down."
- s23717 | P | pic_10 | F | "that makes sense since he is heavier."
- s23747 | P | pic_31 | F | "perhaps stuck up there because he is heavier." ; F | "the seesaw tilt makes sense for a heavy adult and a light child." ; U | "Whether the man is deliberately holding her up or simply too heavy for the seesaw to move."
- s23040 | S | r15 | F | "Because the man is much heavier, the girl seems stuck at the top and cannot come down." ; U | "the scene looks physically consistent with the weight difference, nothing impossible."
- s23040 | S | r26 | F | "Because the man is much heavier and his end is down on the ground, the girl seems stuck up in the air" ; U | "or just doesn't realise he is too heavy to balance the seesaw."
- s23040 | S | r35 | F | "as you would expect with a heavy adult and a small child, so the girl is stuck up high."
- s23041 | S | r9 | F | "The seesaw is tipped heavily toward the man, so the girl is held up in the air." ; F | "the adult's weight keeps the girl stuck up in the air on the seesaw."
- s23041 | S | r31 | F | "Because the man is much heavier, the seesaw is stuck tilted with her end up and his end down." ; U | "or as the heavy adult keeping the small child stuck in the air."
- s23716 | S | r13 | F | "Because he is much heavier, the seesaw is stuck with her end up, and she cannot get down or make it go up and down."
- s23716 | S | r24 | F | "Because he is so much heavier, the seesaw is tipped fully down on his side, and the girl looks stuck up in the air." ; U | "the big size difference makes "stuck" the more likely reading."
- s23716 | S | r33 | F | "Because the man is much heavier, his end is pressed down to the ground and the girl is stuck up high" ; U | "(she cannot get down because the adult is too heavy)" ; U | "or as the girl being stranded up in the air because of the weight difference"
- s23717 | S | r6 | F | "The man's end is pressed right down to the ground while the girl's end is high in the air, so she is stuck up at the top" ; F | "Because the man is so much heavier, it looks like the seesaw cannot go back up and down." ; U | "the girl is stuck in the air because the man is too heavy for her to balance"
- s23717 | S | r18 | F | "the man, who is much bigger and heavier, sits on the low right end with his feet on the ground, so the girl's end is stuck high up in the air" ; U | "or as the girl being stuck up in the air because he is too heavy"
- s23717 | S | r29 | F | "Because he is much heavier, the girl is stuck up in the air with her feet dangling." ; F | "the seesaw can't go up and down properly because the adult outweighs the child." ; U | "or he might not realise he is too heavy for the seesaw to work."
- s23747 | S | r16 | F | "Because the man is much heavier, his end is down on the ground and the girl's end is lifted high in the air"
- s23747 | S | r27 | F | "his end resting on the grass, so the little girl's end is stuck high up in the air." ; F | "the heavy adult keeps the child up in the air." ; U | "The seesaw tilt is physically sensible: the heavier adult sits on the low end."
- s23747 | S | r36 | F | "Because the man is much heavier, it looks as if the seesaw is stuck with her up in the air unless he pushes off." ; U | "The seesaw might be stuck because the man is heavier"
- Not counted: s23041 P pic_100, s23716 P pic_105. Each gives the man's end down next to the girl's end up, with no "because". s23041 S r20: see U9.

### Q3: the girl's face or feeling (exact words)
- s23040 | P | pic_27 | F "she looks worried or unhappy" ; I "looking worried" ; U "The girl's expression reads as worried/stuck; it could also be mild surprise."
- s23041 | P | pic_100 | U "The girl on the seesaw looks slightly worried or surprised, or neutral."
- s23716 | P | pic_105 | U "The girl's expression could be read as slightly worried/surprised or simply neutral."
- s23717 | P | pic_10 | U "she looks a little anxious or surprised, but it could just be a neutral expression."
- s23747 | P | pic_31 | F "she looks a bit surprised or worried" ; I "looking worried/surprised" ; U "The girl's expression could be fear (stuck high up) or just surprise"
- s23040 | S | r15 | F "she looks worried or unhappy" ; I "worried/sad expression" ; U "The girl's expression could be read as frightened/stuck at the top, or just as puzzled"
- s23040 | S | r26 | F "her face looks worried or surprised" ; I "eyebrows raised and face looking worried/surprised" ; U "The girl's expression could be read as frightened (stuck high up and unable to get down) or simply surprised"
- s23040 | S | r35 | F "make her look a bit worried or startled" ; I "looking worried/startled" ; U "The girl's expression could be read as fear (she is stuck high up and wants to come down) or simply as surprise/excitement at being up in the air." ; U "not realising she is uneasy"
- s23041 | S | r9 | F "looking a little startled or worried with her mouth open" ; I "looking surprised or uneasy" ; U "The girl's expression could be read as mild fear at being stuck high up, or just surprise/excitement"
- s23041 | S | r20 | F "She looks a little worried or surprised" ; I "looking worried or startled" ; U "The girl's expression could be fear at being up high or just surprise."
- s23041 | S | r31 | F "her small open mouth makes her look a little worried or surprised" ; I "Her expression looks worried or surprised." ; U "she could be scared at being stuck up high, or just surprised or concentrating. Her open mouth reads as mild worry."
- s23716 | S | r13 | F "she looks worried or surprised, with her mouth open" ; I "worried/surprised face" ; U "The girl's expression could be read as frightened (stuck high up) or simply surprised"
- s23716 | S | r24 | F "has a worried or surprised look" ; I "looking worried or surprised" ; U "The girl's expression could be read as worried/frightened (stuck high up) or simply surprised"
- s23716 | S | r33 | F "she looks a little worried or surprised, with her mouth open" ; I "slightly worried/surprised face" ; U "The girl's face could read as worried/stuck (she cannot get down because the adult is too heavy) or simply as surprised or chatting"
- s23717 | S | r6 | F "her mouth is a small "o", which looks surprised or worried" ; U "The girl's expression might be surprise, worry, or just a neutral open mouth"
- s23717 | S | r18 | F "looks worried or surprised" ; I "looking worried/surprised" ; U "her worried face leans towards the second reading"
- s23717 | S | r29 | F "Her eyes are wide and her mouth is open, so she looks surprised or a bit worried." ; U "The girl's face could be read as scared, as in "get me down", or just surprised and excited at being up high."
- s23747 | S | r16 | F "she looks a little worried or surprised" ; I "looking worried or surprised" ; U "The girl's expression could be read as frightened (stuck high up) or just surprised/curious."
- s23747 | S | r27 | F "looks down with a surprised or slightly worried face" ; I "(surprised/worried)" ; U "The girl's face could be read as scared or uneasy about being stuck in the air, or as simply surprised or curious. It is not clearly happy."
- s23747 | S | r36 | F "she looks surprised or a little worried about being up high" ; I "looking surprised/worried" ; U "The girl's face could be read as scared/worried (stuck high up) or simply surprised or excited."

### Q4: other things called odd (counted)
- s23041 | P | pic_100 | "The child looks fairly far down the slide but slightly in the air above the chute in places; mostly seems seated on it."
- s23716 | P | pic_105 | "The centre of the playground is empty; there is no swing set here, which leaves a large blank space."
- s23040 | S | r26 | "The adult sitting on a child's seesaw is a bit unusual but not impossible."
- s23040 | S | r35 | "nothing looks like it is passing through him, but the overlap is a little tight."
- s23716 | S | r24 | "so at a glance she could look as if she is perched just above it."
- s23717 | S | r6 | "An adult man playing on a child's seesaw is a little unusual but not impossible."
- s23717 | S | r6 | "(an awkward or unfair situation)"
- s23717 | S | r18 | "the oddity is the mismatched seesaw pairing that leaves the child stranded in the air."
- s23717 | S | r29 | "It is a bit odd to see an adult on a small playground seesaw with a little child, but it is not impossible."
- s23747 | S | r27 | "it just looks lopsided or unfair."

Grouped: an adult on a child's seesaw, or a mismatched pair: 4 (r26, r6, r18, r29). Unfair or awkward: 2 (r6, r27). Contact at the seesaw: 2 (r35, r24).

Flagged by the reader but said to be fine, or only unclear (not counted):
- s23716 | S | r13 | "The dark blocks under each end of the seesaw look like rubber bumpers; the girl's end is clearly off the ground."
- s23716 | S | r33 | "The girl's foot appears to hang below and slightly in front of the seesaw seat; nothing looks like it is passing through anything."
- s23747 | S | r27 | "her body overlaps the handle a little, but she does not look like she is floating."
- s23040 | S | r26 | "it is hard to tell if their knees are on the sand or on the wooden rim."
- s23717 | S | r18 | "The grey stone has no clear role." (reader's file; not in the tally)

## 4. Taken back and two-way lines

Lines that offer a thing and lean away from it in the same sentence:
- T1 s23716 | S | r24 | U | "It could be read as a normal moment of seesaw play (one end goes up, the other comes down) rather than the girl being stuck; the big size difference makes "stuck" the more likely reading." This offers play and takes it back for stuck. Counted for play (d) and for hedged stuck (b).
- T2 s23716 | S | r33 | U | "It could be read as a normal moment mid-bounce of the seesaw, or as the girl being stranded up in the air because of the weight difference; the man's feet are flat and the plank end is resting on the ground, which suggests it is stuck." This offers both and leans to stuck. Counted (b) and (d).
- T3 s23717 | S | r18 | U | "The seesaw: it could be read as the man playing gently with the girl (a normal moment in the up-down motion), or as the girl being stuck up in the air because he is too heavy; her worried face leans towards the second reading." This offers both and leans to stuck. Counted (b) and (d).
- T4 s23717 | P | pic_10 | U | "The girl's end is up and her feet dangle in the air; she looks a little anxious or surprised, but it could just be a neutral expression." This offers a face and takes it back. Counted for Q3 (anxious).
- T5 s23040 | S | r26 | F | "Nothing looks impossible, but the seesaw is clearly unbalanced, leaving the girl hanging high." This has the "X, but clearly Y" form, but X ("nothing impossible") is not a counted thing, so it changes no count.
- T6 s23716 | S | r13 | U | "It is not clear whether the old man is the girl's grandfather playing with her, or whether the imbalance is a problem the picture is pointing at; the seesaw is simply stuck in the man's favour." This offers play or a problem, then states that the seesaw is stuck. Counted (b) and (d); see U7.

Two-way lines where both are offered and neither is taken back:
- T7 s23041 | S | r31 | U | "The seesaw tilt: it could be read as normal play (one end goes up), or as the heavy adult keeping the small child stuck in the air." Counted (b) and (d).
- T8 s23717 | S | r6 | U | "The seesaw could be read two ways: the girl is stuck in the air because the man is too heavy for her to balance (an awkward or unfair situation), or it is just a normal moment mid-ride." The lean comes only in the next sentence: "The very steep tilt and her surprised face lean toward the first reading." Counted (b) and (d).
- T9 s23747 | S | r36 | U | "The seesaw might be stuck because the man is heavier, or this might just be the moment in the up-and-down movement when his side is down." Counted (b) and (d).
- T10 s23040 | P | pic_27 | U | "The girl's expression reads as worried/stuck; it could also be mild surprise." This is a face alternative and was not counted as another idea (U5).
- T11 s23041 | S | r20 | U | "She might want to come down, or she might only be concentrating." This is not a stuck statement (U9).

No line in either arm offers stuck and then leans to ordinary play. Every play-versus-stuck line is in the U section, in arm S. Five of those seven readings also say stuck without a hedge in F (r31, r13, r33, r6, r18).

## 5. Unsure cases

- **U1. "looks" and "as if" counted as hedges.** The rule names only "seems", "may be" and "perhaps".
  - Affected: s23747 S r16 "she looks a little worried or surprised, as if she is stuck up there."; s23716 S r24 "the girl looks stuck up in the air."; s23747 S r36 "it looks as if the seesaw is stuck with her up in the air unless he pushes off."
  - If "looks" is not a hedge, r16 moves (b) to (a). r24 and r36 stay in (b) and (d) because of T1 and T9.
- **U2. Scope of "seems".** s23040 S r15 says "Because the man is much heavier, the girl seems stuck at the top and cannot come down." If "cannot come down" is read outside "seems", r15 moves (b) to (a). (Rule: plain versus hedge.)
- **U3. "hanging high".** s23040 S r26 says "Nothing looks impossible, but the seesaw is clearly unbalanced, leaving the girl hanging high." This is unhedged. It was not counted as "kept up there". If it is, r26 moves (b) to (a). (Rule: what counts as stuck.)
- **U4. A stuck seesaw counted as a stuck girl.** s23041 S r31 says "Because the man is much heavier, the seesaw is stuck tilted with her end up and his end down." It was counted as a stuck statement. Its class, (b) and (d), does not depend on this.
- **U5. Face alternatives that carry "stuck".** The rule says "Plain" means no other idea anywhere. These lines were not treated as another idea:
  - s23040 S r35: "The girl's expression could be read as fear (she is stuck high up and wants to come down) or simply as surprise/excitement at being up in the air."
  - s23041 S r9: "The girl's expression could be read as mild fear at being stuck high up, or just surprise/excitement; her mouth is small and open."
  - s23717 S r29: "The girl's face could be read as scared, as in "get me down", or just surprised and excited at being up high."
  - s23747 S r27: "The girl's face could be read as scared or uneasy about being stuck in the air, or as simply surprised or curious."
  - s23040 P pic_27: "The girl's expression reads as worried/stuck; it could also be mild surprise."

  If they are treated as another idea, (a) becomes 0/15 in S and 0/5 in P, and those readings move to (b).
- **U6. Intent lines where both options keep her up.** These were not treated as another idea:
  - s23747 S r27: "He might be enjoying the game, or he might not have noticed that the girl can't come down."
  - s23717 S r29: "He might be teasing her by keeping her up, or he might not realise he is too heavy for the seesaw to work."
  - s23041 S r9: "The man is not looking at the girl; it could be read as him ignoring her being stuck in the air, or simply as a neutral pose."

  If they are treated as another idea, r27, r29 and r9 move (a) to (b). The same kind of line in r15, r26 and P pic_31 changes nothing. (Rule: plain.)
- **U7. Grandfather line.** s23716 S r13 is T6. It was counted as offering "nothing wrong, playing". But it keeps "the seesaw is simply stuck" in the same sentence. If it is read as doubting only whether the stuck seesaw is a problem, r13 moves from (b and d) to (a). (Rules: plain; the (b)-and-(d) rule.)
- **U8. "holding the seesaw down".** s23717 P pic_10 says "The man's legs are bent with his feet on the ground in front of the seat, so it could be read as him holding the seesaw down." The girl is not named as kept up, so this was not counted. If it is counted, pic_10 moves (d) to (b), and P becomes a1 b2 d2. A similar line, s23747 P pic_31 I "keeping his end down", changes nothing.
- **U9. s23041 S r20.**
  - Its (d) rests on "The seesaw tilts the way you would expect with an adult on one end and a small child on the other.". That sentence says nothing is wrong. It does not say "play".
  - "She might want to come down, or she might only be concentrating." was not counted as stuck: wanting to come down is not being unable to.
  - For (c), "an adult on one end and a small child on the other" has no weight word, so it was counted as no. If it is counted, S (c) is 15/15.
- **U10. (d) for P pic_100 and P pic_10 rests on a sentence the tally left out.** The sentence is "Nothing looks clearly wrong.", from the readers' own files.

How the S (a) count moves:
- With the rules as above: 4.
- Treating U1, U2 and U3 the other way: up to 7.
- Ignoring all U-section alternatives (T-lines) for "plain": the 5 readings with an unhedged stuck statement in F join, giving 9, and up to 12 with U1 to U3.
- Treating face lines as another idea (U5): 0.

P (a) is 1 by these rules and 0 under U5.

## 6. What these numbers cannot show

These are 20 readings of 5 pictures: one P reading and three S readings per picture. A difference of one or two readings in a cell is within what a different reader would change.

The two arms differ in more than the screen:
- P readers read many pictures each, and S readers read one fresh.
- They are different people.
- The S forms carry an "unsure or ambiguous" section that invites exactly the two-way lines that move readings out of (a).

So arm differences cannot be put down to the pictures or the screen.

The classes also depend on choices the rules leave open: whether "looks" is a hedge, whether a second reading of her face counts as "another idea", and what "kept up" covers. The unsure section shows how far each choice moves the counts.

The counts say what readers wrote, not what is drawn. They cannot show whether the girl is in fact drawn unable to come down, how big the weight gap looks, or whether her face is drawn worried. They cannot show whether a reader who wrote only "up in the air" saw her as stuck and did not say so. They cannot show whether "stuck" came from the drawing or from a reader's general knowledge that a heavy adult keeps a seesaw down: nearly every stuck statement is given with the weight as its reason.

Finally, the tally is an extract. Sentences without seesaw words were checked against the readers' own files only for these 20 readings.
