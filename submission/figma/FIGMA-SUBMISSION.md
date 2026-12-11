# LifeTwin: Figma track submission pack

Gathered 2026-10-24, read-only, with the Figma MCP tools (`get_metadata`, `get_screenshot`, `whoami`). Nothing in Figma was changed.

Sources used below:
- **[F]** live Figma file metadata (get_metadata), read on 2026-10-24
- **[L]** state ledger `figma_judging_state.json` (session scratchpad `design/`; archived copy in `~/lifetwin-design-archive/2026-10-24`)
- **[P]** plan `figma-judging-plan.md` (same folder)
- **[SL]** stage log in `docs/cal-hacks-submission.md`, section "Figma-track stage log" (repo main at `a062dda`)
- **[M]** memory note `figma-design-file.md` (track requirements, taken from `docs/cal-hacks-submission.md`)
- **[R]** repo files named inline

---

## (a) Links

### Files
| What | Link |
|---|---|
| Main design file ("bear file", LifeTwin) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc |
| Figma Slides deck (10 slides, per [L]) | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J |
| Repo | https://github.com/ViktorOsadsky/lifetwin |
| Older team file (drafts; its Cover links to the bear file, per [L], [M]) | https://www.figma.com/design/HijjDCe1bvFQDlz8upTSWy |

### Judging pages in the bear file (in judge order) [F]
| Page | Deep link |
|---|---|
| ▶ Cover | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-2 |
| ▶ 3-minute story (prototype) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-3 |
| ▶ Judge challenge | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-4 |
| ▶ Trust & honesty | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-5 |
| Design system | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-6 |
| All screens | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=102-7 |
| Twin · Assets (sprite library for Flutter) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=52-2 |
| Generated art (style, character sheets, plates) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=0-1 |
| Final screens · painted card (earlier V set and base components) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=31-2 |

### Key frames and sections [F]
| What | Deep link |
|---|---|
| Cover frame | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=106-2 |
| 3-minute demo section (10 frames, each with a caption) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=103-7 |
| 2-minute cut section (7 frames) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=103-8 |
| Judge challenge section (7 frames) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=121-63 |
| Trust & honesty frame | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=128-58 |
| **Experiment with your twin, section (17 frames, Y-1 to Y-17)** | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=131-762 |
| Y-1 Experiment hub | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=136-11428 |
| Y-3 Side-by-side result | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=131-895 |
| K: Home and health score section | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=142-3629 |
| ScoreCard v2 component set (6 variants) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=149-13165 |
| Twin sprite component set (51 variants) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=52-667 |
| Design system: Components section | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=130-229 |

### Prototype flows
The flow names and starting frames come from [L] (`round2.flows`), and each starting frame was confirmed in [F]. The MCP read tools don't expose prototype settings, so these proto URLs are **built by hand from the standard Figma URL format and haven't been opened. Click each one once before submitting.**

| Flow | Starting frame | Prototype URL |
|---|---|---|
| 3-min demo | V-2 Onboarding talk `145:2921` | https://www.figma.com/proto/m2vIKuVlQQSa9m3ELVRdZc?page-id=102%3A3&node-id=145-2921&starting-point-node-id=145%3A2921 |
| 2-min demo | S-1 Ways in (2-min) `124:1740` | https://www.figma.com/proto/m2vIKuVlQQSa9m3ELVRdZc?page-id=102%3A3&node-id=124-1740&starting-point-node-id=124%3A1740 |
| Judge challenge | Y-1 Hub (judge) `136:10822` | https://www.figma.com/proto/m2vIKuVlQQSa9m3ELVRdZc?page-id=102%3A4&node-id=136-10822&starting-point-node-id=136%3A10822 |

Fallback: open the page, then press Present (▶). Figma lists all three flows in the prototype sidebar.

### Slides, key slides (node ids from [L])
| Slide | Link |
|---|---|
| 1 Title | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J?node-id=2-2 |
| 6 Experiment | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J?node-id=3-16 |
| 8 Design system | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J?node-id=4-5 |
| 9 Process | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J?node-id=4-28 |
| 10 Demo and links | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J?node-id=4-70 |

---

## (b) Images (`images/`)

All were exported with `get_screenshot` and checked visually. None is blank.

| # | File | Caption |
|---|---|---|
| 01 | `01-cover-page.png` | **Cover.** It has the one-line promise, the team, links, the "What is real in this demo" mode legend (Real, Server, Opt-in, Fixture) and Mochi in the sunny room. Everything is built from native frames and component instances. |
| 02 | `02-3-minute-story-prototype-flow.png` | **3-minute story.** The "3-min demo" prototype flow has 10 phone frames in demo order, each with a caption card for timing and source. |
| 03 | `03-3-min-flow-start-V-2-onboarding.png` | **Flow start.** V-2 Onboarding talk is the starting frame of the "3-min demo" prototype. |
| 04 | `04-2-minute-cut-prototype-flow.png` | **2-minute cut.** The "2-min demo" flow has 7 frames. |
| 05 | `05-judge-challenge-flow.png` | **Judge challenge.** The "Judge challenge" flow runs through before/after, tiny difference, no number, rough guide, offline failure and outside-AI-down failure, each with a recovery caption. |
| 06 | `06-trust-and-honesty.png` | **Trust & honesty.** Model-card facts are quoted exactly, with the observational-not-causal rule, status gating, privacy, and the 911 handling screen (Z-19). |
| 07 | `07-experiment-section-17-frames.png` | **Experiment with your twin.** All 17 Y frames in section 131:762 ("approved 8.6 / 8.8"), as an overview strip. |
| 07a | `07a-experiment-Y-1-to-Y-8.png` | **Experiment, close-up 1.** Y-1 Hub, Y-2 Sleep, Y-3 Side by side, Y-4 Tiny difference, Y-5 Years 1–5 curve, Y-6 Weight, Y-7 Smoking and Y-8 No number. |
| 07b | `07b-experiment-Y-9-to-Y-17.png` | **Experiment, close-up 2.** Y-9 Age, Y-10 Profile, Y-11 Ideas, Y-12 Room, Y-13 Learning, Y-14 Ideas (no memory), Y-15 Result states, Y-16 Rough guide and Y-17 Rough tiny. |
| 08 | `08-home-health-score-K-section.png` | **K · Home and health score.** Score-first home screens built on the ScoreCard v2 component, with side notes. |
| 09 | `09-design-system-page.png` | **Design system.** It shows 24 colour variables, 23 space and radius variables, 17 text styles (Fredoka, Atkinson Hyperlegible), the component sets (ScoreCard v2, LeverRow, HonestyDock, ResultCard, BearArray, StatusTag and others) and the twin sprite sheet. |
| 10 | `10-twin-sprite-component-set-51-variants.png` | **Twin component set.** It has 51 variants across type (bear or human), look (default or cal_hat) and pose. Every component name is its Flutter asset path. |
| 11 | `11-all-screens-page-overview.png` | **All screens.** 10 sections are organised by flow: V, R-V, Y, Z, S, Q, R, H, K and U. |
| 12 | `12-generated-art-character-sheets.png` | **Character sheets** on the Generated art page: bear, bear in Cal hat, human, and demographic variants. These are the reference art behind the sprites. |
| 13 | `13-slides-01-title.png` | Slides deck, slide 1: title. |
| 14 | `14-slides-06-experiment.png` | Slides deck, slide 6: Experiment with your twin. |
| 15 | `15-slides-08-design-system.png` | Slides deck, slide 8: "Real Figma craft, end to end" design-system stats. |
| 16 | `16-slides-09-process.png` | Slides deck, slide 9: the process, Claude Design → critic gate → Figma → Flutter. |

**Not captured:** no image shows the prototype connection arrows. `get_screenshot` renders node content only, without prototype links. If you want one, open a story page in Prototype mode and take a manual screenshot.

---

## (c) How Figma helped

**What lives in Figma**
- **Judging presentation.** Six pages run in judge order: Cover, 3-minute story, Judge challenge, Trust & honesty, Design system and All screens. [F] (page list), [P] (page plan)
- **Three prototype flows**: "3-min demo", "2-min demo" and "Judge challenge". [L] `round2.flows`
  - The 3-minute story section holds 10 phone frames; the 2-minute cut holds 7, and the Judge challenge section holds 7. [F]
  - The plan calls the frames a "prototype replay, not live", meant as a backup if the phone demo fails. The pages carry that label. [P], [F]
- **The Experiment ("what-if") flow was ported to Figma** as 17 native frames, Y-1 to Y-17, in section 131:762. The section is named "approved (8.6 / 8.8)". [F], [L] `round2.Y`
  - An accessibility pass on the port fixed clipped age text and widened speech bubbles. It also made rough-guide chips and the close button 48 pt and set the minimum text size to 17 px. [L] `round2.Y.a11yPass`, `a11yPass2`
  - After those fixes, fresh critics scored the port 8.4 for design and 8.3 for accessibility. [M]
- **All screens.** 10 sections are organised by flow: V, R-V, Y, Z, S, Q, R, H, K and U. They contain 104 frames at 390×844, the phone-screen size. [F] (counted from metadata)
  - Slide 8 says "98 screens as native frames with auto layout". That figure isn't reconciled with the 104 count here. Some frames may be variants or duplicates.

**Design system** [F] (Design system page), [L]
- There are 47 variables in the "LifeTwin" collection: 24 colour, plus 23 space and radius (11 radius, 12 space). [F] swatch and token count; [L]: 46 reused + `teal-dark` created
- There are 17 text styles in Fredoka and Atkinson Hyperlegible. [F]
- **Components**
  - ScoreCard v2 has 6 variants: Home, Reveal, Rough guide, Large text, Missing inputs and Can't score. It has Value and Tagline properties. [F], [L] `round2.ScoreCardV2`
  - LeverRow (Changed or Same), ResultCard (Arrays or Tiny), HonestyDock, BearArray and BearArray/Head (6 states), and StatusTag (3 states) were built from the Y screens. [F]
  - The base components come from the earlier set: LipButton, BackButton, Bubble, Chip, DockButton, Option, Tab, Tile, Dot, DotArray, StepDots, MoodTag and PlateWindow. There are also 33 icon, item and decoration symbols. [F] (page 31:2), [L] `existing.components`
- **Twin component set (52:667).** It has 51 variants. [F], [L] `twinV2.variantCount`
  - A v2 sprite section (100:19) holds 34 sprite components. [F], [L] `twinV2.spriteComps`

**How it fed the Flutter build**
- **Sprites and scene art.** The "Twin · Assets" page is the production sprite library for the Flutter app. [F] (page 52:2 cover text), [R] `docs/design/painted-card-direction.md` §6
  - Every component is named after its Flutter asset path: Figma `twin/bear/pose/walk_side` = file `app/assets/twin/bear/pose/walk_side.png` = Dart path `'assets/twin/bear/pose/walk_side.png'`. Exports run at 1x, 2x and 3x.
  - `app/assets/twin/manifest.json` records Figma node ids: 22 `figmaComponentId` and 16 `figmaTwinVariantId` entries. [R]
- **Screen designs.** Per the stage log, the screens were explored and critic-gated in Claude Design. The approved screen references handed to the Flutter build were the Claude Design exports committed to GitHub. [SL] Prototyping and Handoff
  - The Figma screens are native ports of those approved sets, using the same tokens and type, made for judging. [P] build rules: "Port only critic-approved sets"; slide 9
  - Don't claim the Flutter screens were generated from Figma.
- **Process shown in the deck:** Claude Design canvas → critic gate (two fresh critics; a set passes at 8.5 or higher with zero blockers) → Figma (native frames, auto layout, variables, components, prototype flows) → Flutter. [Slides slide 9]

---

## (d) Figma-track requirements checklist

The requirements list comes from [M], which took it from `docs/cal-hacks-submission.md`. Check it against the current Devpost page.

| Requirement | Status | Notes |
|---|---|---|
| Figma Slides deck | **Done** | https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J. The ledger lists 10 slides; 4 were exported and checked here. Also fill the "Final slides: [fill in]" line at the bottom of `docs/cal-hacks-submission.md`. |
| Figma files embedded in Devpost, plus repo link | **Not done** | The links are ready, above. Embedding happens on Devpost from Daniel's account. |
| Demo video of 3 minutes or less | **Not done** | The Cover page still says "Demo video: Coming soon (TBD)". A script exists at `docs/submission/demo-video-script.md`. |
| Stage log, 200 words or less per stage | **Drafted, not final** | There are 4 stages: Ideation 111 words, Prototyping 105, Handoff 121 and Code generation 117 (counts include the Tools line). All are under 200. Minutes and ratings are still `[fill in]`. The Prototyping entry says Figma was used "for the asset library" only, which now understates the Figma port and prototypes. Daniel should update it. |
| File shared with "Anyone with the link" | **Unknown, Daniel only** | The read-only tools can't check or change sharing. Daniel must set **both** the design file and the Slides deck to "Anyone with the link can view" himself. |
| Edu verification | **Unknown, probably met; Daniel to confirm** | `whoami` shows the Figma account (Stanford email) on a plan with tier **"student"**. Whatever verification the track asks for is Daniel's to complete or confirm. |

### Other things Daniel should check before submitting
- **Team names don't match.** The Cover page and slide 1 say "Daniel Qi · Viktor Osadsky · Justin (FlareYun)". `docs/cal-hacks-submission.md` lists four people: Justin Wu, Viktor Osadsky, Daniel Qi and Shivam Vishal Patel. The ledger also says "confirm with Daniel".
- **Review status doesn't match.** Slide 9 lists critic scores for Z (8.9 / 8.6) and S (8.7). The All screens sections Z and S are still named "(in review)", and Z-19 on the Trust page carries an "In review" tag.
- **Prototype links haven't been tested.** Open each proto URL once while logged out, after sharing is set to "Anyone".

## New sections (round 3, 2026-10-25)

Ported from the approved Claude Design boards as native auto-layout frames on the **All screens** page:

| Section | Link | Frames |
|---|---|---|
| I2 · Ideas for you | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=171-9055 | 12 screens + 2 notes |
| K-HZ · Health score (centred) | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=171-9059 | 4 screens + 1 note |
| VC · Continuous voice | https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc?node-id=171-9063 | 8 screens + 1 note |

- **New components** (Design system page): EffectChip, IdeaCard, StatusPill and Idea icon, plus three new ScoreCard variants. The Mochi poses are instances of the existing 51-variant twin set.
- **New prototype flows:**
  - Ideas: Home "Today's idea" → Ideas list → Another idea → idea detail.
  - Voice: Speaking → Listening → Thinking → Speaking.
- **Screenshots:**
  - images/20–22: one per section.
  - images/23–24: the IdeaCard and StatusPill component sets.
  - images/25–27: preview vs Figma comparisons.

## Workflow PDF (2026-10-25)

`LifeTwin-Figma-Workflows.pdf` (23 landscape pages, about 7 MB) is the curated set of screenshots to submit. It is ordered by the track's four-stage log:
- Ideation, pages 3–7: inspiration (Pokémon Sleep, Neko Atsume, Pou, Rilakkuma, Mii and others, study only), character sheets and the reference sheets.
- Prototyping, pages 8–17. It shows five prototype flows, the Experiment, Ideas, Health score and Voice sets, Trust & honesty, and the preview-vs-Figma checks.
- Handoff, pages 18–20. It shows the design system, the new components and the twin sprite library named by asset path.
- Code generation, pages 21–22. It shows how a Figma node id maps through the manifest and Dart to the running app.
- The Slides deck, page 23.

Rebuild it with `build.py`. The new images are:
- 28: ScoreCard v3;
- 29: EffectChip;
- 30a–d: the Ideas flow frames;
- 31a–d: the voice frames.

Before the export, the reviewer's two blockers were fixed in Figma:
- The Ideas prototype wiring was wrong.
- The ScoreCard master still showed "+0.04"; it now shows "+0.11". Its description now uses the centred definition, and the frame is renamed v3.

Smaller fixes made at the same time:
- Long screens now scroll in the prototype.
- The voice loop now advances on a 2.5 s timer.
- The "Mochi is walking" pill is now 48pt tall.

Resolved: the young-person "Rough guide" ScoreCards on K-7, K-7b, K-7c and K-11 now show +0.22, matching K-HZ-4. All of them read "Healthier than 64 of 100 people your age".
