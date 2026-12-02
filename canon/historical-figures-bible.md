# RECURRING HISTORICAL FIGURES — Bible

### Version 1.0 — Dec 2 2026. Built from the Story 1 and 2 manuscripts and published panels.

Real people who may return. Each entry: what the manuscripts established, what to keep consistent, and what the images locked in. Reference images are `references/approved/<name>-NN.webp`; style block on every prompt.

---

## THEODORE ROOSEVELT — "Uncle Teddy" (Story 1; returns Story 4, 1910)

**Established in text (Story 1):**
- "Enormous": a large man on a large horse (**Texas**), the only mounted officer; "a campaign hat and a pair of eyeglasses and a set of teeth visible from a considerable distance."
- Shouts **"BULLY!"** at anything, even bad news. Fearless; rounds hit men beside him and he doesn't turn his head.
- Recruits Danny and Daniel on the spot ("Where's your regiment?" / "Keep that one alive").
- After Daniel knocks him off the horse, mud and blood on the boy's face: *"You saved my life."* Declares: "you do not call me Colonel... You call me **Uncle Teddy**. Family doesn't stand on ceremony." Hears "The Bull" and visibly has an idea (the Bull Moose party, Story 4).
- Crouches to Daniel's level at parting: *"I'm going to remember this... There will be days you won't believe you were the boy on this hill."* Last words: *"Goodbye, Bull."*

**Consistency rules:** BULLY; the crouch; he calls Daniel "Bull"; he is warm, never a villain; Danny and Daniel are family to him from here on. At Story 4 (1910, age 51) he recognizes them immediately.

**Visual canon (panels S1-p44, p61, p58, p51):** round wire-rimmed spectacles, thick bristling walrus mustache, big toothy grin, wide-brimmed campaign hat, khaki Rough Rider uniform, **yellow neckerchief over a blue polka-dot bandana**, bandolier, barrel chest. Approved refs: `teddy_roosevelt-01` (portrait), `-02` (grin), `-03` (full body). The published panels are stylized; for a stronger likeness use the flux-2-pro candidates in `references/generated-refs/teddy_roosevelt/` (pending approval) with a "real Theodore Roosevelt" description and the Mignola style block. 1910 version: older (51), same glasses and mustache, civilian suit or Sorbonne dress.

---

## CHRISTOPHER WALLACE — Biggie / "Big Poppa" (Story 2)

**Established in text (Story 2):** age 20, "the size of civic infrastructure," unhurried, sleepy-eyed, heavy-lidded, a brain running at three times his body's speed. Raps *in the middle of eating*, a beef patty in one hand and in the other **a brown paper bag and a pencil stub** (the lyric pad). Stands "on two roads at once": the corner (two visits from the man from the corner, both declined) and the pencil. Wears a **Coogi sweater** in the heat. Daniel calls Danny "Big Poppa" and Wallace writes two words on the bag, underlines them. Says: *"Your shorty's a star, Big Poppa."*

**Consistency rules:** never name him as a plain victim or mythologize; he is a kid with a pencil. The paper bag and pencil are his signature prop. If he returns (not planned), he is older and the prop is still there. Daniel's memory of him is "the big man in the sweater." Danny does not write his famous name in the journal.

**Visual canon (panels S2-p40, p51, p33, p53, p41, p56):** heavyset, heavy-lidded, strong jaw; multicolor Coogi sweater, gold chain with medallion; maroon jacket and "Brooklyn" tee in one panel; small gold earring; paper bag and pencil. Approved refs: `biggie-01` (close-up), `-02` (rapping), `-03` (maroon jacket, patty, bag).

---

## HOW TO ADD A NEW RECURRING FIGURE

For any real person who may return: copy the entry shape above, pull 3 hero panels from `data/panel-manifest.json` into `references/approved/<name>-NN.webp`, add a `Character(...)` entry in `tools/build_character_docs.py`, and rebuild.
