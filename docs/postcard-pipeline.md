# Postcard pipeline (author-confirmed Nov 23 2026)

The postcard is a **photo-realistic selfie composite** of Danny and Daniel laid over a comic-style scene from the story.

| Step | What | Model / tool | Output |
|------|------|--------------|--------|
| 1 | Scene from the story, in the story's comic style (no characters needed in frame) | Generic **FLUX Pro (latest)** on Replicate | `postcard-bg.webp` |
| 2 | Realistic **selfie photo of Daniel** in story-appropriate clothing, transparent background | `dannyboy2323/lora-flux-danielbull23` | `postcard-daniel.png` (RGBA) |
| 3 | Same for **Danny** | `dannyboy2323/lora-flux-daddanny23` version `dbaba4426c485e861ed16602557bab37b31f2780263c4945412d5a490bf543d9` | `postcard-danny.png` (RGBA) |
| 4 | Layer step 1 (background), step 2 (Daniel), step 3 (Danny); line them up so they look like they are posing for one selfie | `tools/compose_postcard.py` (was manual) | `postcard.webp` |

Notes
- The LoRA models return opaque images; "transparent background" means background removal after generation (`rembg`, optional dependency: `pip install rembg`). `compose_postcard.py --remove-bg` does this.
- Danny and Daniel are real-looking here, not Mignola-inked. Daniel is always fully clothed; never disable the safety checker.
- Fun Police never appear in the postcard.
- Layout presets are in `compose_postcard.py` (`selfie` default: Daniel left, Danny right, heads close, Danny slightly behind). Visual QA of alignment/likeness is still required.
- Prompts, seeds, and versions for each step go in the story manifest and `prompts/registry.json`.
