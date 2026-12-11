"""Builds the Figma-track workflow PDF from the submission screenshots.

Usage: python3 -I build.py <images_dir> <app_crop_png> <out_html>
Then print the HTML to PDF with headless Chrome.
"""
import html
import sys

IMG, APP, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
F = "https://www.figma.com/design/m2vIKuVlQQSa9m3ELVRdZc"
SLIDES = "https://www.figma.com/slides/K5ej4AMQ5ca1XXUFCfVN8J"
PROTO = "https://www.figma.com/proto/m2vIKuVlQQSa9m3ELVRdZc"


def img(name, cls=""):
    return f'<img class="{cls}" src="file://{IMG}/{name}" alt="">'


def local(name):
    return f'<img src="file:///private/tmp/claude-503/-Users-dqi26-lifetwin--claude-worktrees-design-handoff-mcp-setup-d0d680/6ec8a244-d0fe-48a1-94e6-6c5d1318288d/scratchpad/subpdf/{name}" alt="">'


def link(url, label=None):
    return f'<a href="{url}">{html.escape(label or url)}</a>'


def page(stage, title, body, caption, links=(), n=None):
    tag = f'<span class="stage s-{stage.split()[0].lower()}">{html.escape(stage)}</span>' if stage else ""
    ls = " · ".join(link(u, l) for l, u in links)
    return f"""
<section class="page">
  <header>{tag}<h2>{html.escape(title)}</h2></header>
  <div class="body">{body}</div>
  <footer><p>{caption}</p>{f'<p class="links">{ls}</p>' if ls else ''}</footer>
</section>"""


def divider(stage, title, what, criteria):
    items = "".join(f"<li>{c}</li>" for c in criteria)
    return f"""
<section class="page divider d-{stage.lower()}">
  <span class="stage s-{stage.lower()}">Stage · {stage}</span>
  <h1>{html.escape(title)}</h1>
  <p class="lede">{what}</p>
  <h3>What this section shows</h3><ul>{items}</ul>
</section>"""


pages = []

# Cover with the criteria map.
pages.append(f"""
<section class="page cover">
  <div class="cover-text">
    <p class="kicker">Cal Hacks 13 · Figma track</p>
    <h1>LifeTwin: our Figma workflow</h1>
    <p class="lede">A pet-game health companion. Mochi the bear helps people see their health score,
    try “what if” changes and check in every day. These are the Figma screens and flows we want judged,
    in the order of the track's four-stage log.</p>
    <table>
      <tr><th>Track asks for</th><th>Where to look</th></tr>
      <tr><td>Stage log: Ideation</td><td>pages 3–7</td></tr>
      <tr><td>Stage log: Prototyping</td><td>pages 8–17 (5 clickable prototype flows)</td></tr>
      <tr><td>Stage log: Handoff</td><td>pages 18–20</td></tr>
      <tr><td>Stage log: Code generation</td><td>pages 21–22</td></tr>
      <tr><td>Figma Slides deck</td><td>page 23 · {link(SLIDES, 'open deck')}</td></tr>
      <tr><td>Figma file + repo link</td><td>{link(F, 'design file')} · {link('https://github.com/ViktorOsadsky/lifetwin', 'GitHub repo')}</td></tr>
    </table>
  </div>
  <div class="cover-img">{img('01-cover-page.png')}</div>
</section>""")

pages.append(page(
    "", "Start here: the whole file at a glance",
    f'<div class="row"><div>{img("01-cover-page.png")}</div><div>{img("11-all-screens-page-overview.png")}</div></div>',
    "Left: the file's Cover page, with the promise, the team, links and a legend saying what is real in the demo "
    "(Real, Server, Opt-in, Fixture). Right: the All screens page, with 100+ native phone frames (390×844) "
    "grouped into sections by flow.",
    [("Cover", F + "?node-id=102-2"), ("All screens", F + "?node-id=102-7")]))

# Ideation
pages.append(divider(
    "Ideation", "Finding Mochi and the room",
    "We turned a lifespan predictor into a warm daily companion. Figma held the character and scene exploration "
    "that set the look of the whole app.",
    ["Inspiration: Pokémon Sleep, Neko Atsume, Pou, Rilakkuma, Mii and others we studied",
     "Character sheets: bear, bear in a Cal hat, human twin and demographic variants",
     "Reference sheets: model sheets, a pose sheet and the room layout that every sprite follows",
     "The painted-card style that every later screen and sprite follows"]))
def refs(items):
    cells = "".join(
        f'<div class="ref"><div class="thumb">{img("refs/ref%02d.png" % n)}</div>'
        f'<p class="rname">{html.escape(name)}</p><p class="rtake">{html.escape(take)}</p></div>'
        for n, name, take in items)
    return f'<div class="refgrid">{cells}</div>'


STUDY = ("Studied for layout, character construction and tone only. No art, characters or branding were copied: "
         "every LifeTwin asset is our own.")
pages.append(page(
    "Ideation", "Inspiration: games and characters we studied",
    refs([(2, "Pokémon Sleep", "The character owns the screen, at about 60% width"),
          (20, "Pokémon Sleep", "A count-up ceremony for the big reveal"),
          (21, "Pokémon Sleep", "Character on the orb: our fortune ball"),
          (3, "Pou", "One room, one verb"),
          (4, "My Talking Tom 2", "Meters live on the button"),
          (5, "Neko Atsume 2", "One contour, one sunbeam: a calm room"),
          (8, "Rilakkuma model sheet", "Arms grow from the body outline"),
          (9, "Kumamon", "A whole bear in one closed shape"),
          (10, "Care Bears", "Belly patch and overlapping limbs"),
          (12, "Animal Crossing: Pocket Camp", "Older characters who are grey, active and ordinary"),
          (6, "Rooms (Apple Design Award)", "A floating island scene"),
          (35, "Pok Pok", "Objects as the menu")]),
    STUDY,
    []))
pages.append(page(
    "Ideation", "Inspiration: customizing, honesty and calm",
    refs([(13, "Nintendo Mii", "Start from a near match, then adjust"),
          (11, "Duolingo Avatar Creator", "Show age with hair, glasses and one line"),
          (16, "Apple Memoji", "Show options on your own character"),
          (19, "Bears Gratitude", "Costume stickers as rewards"),
          (22, "Moonlitt", "One lit orb on navy"),
          (24, "Alto's Odyssey", "Change the light, not the layout"),
          (26, "The Pattern", "Show a range, never a single point"),
          (27, "WeCroak", "Talk about mortality without horror"),
          (29, "Nebula", "Simple percent gauges"),
          (32, "Headspace", "A calm face and soft hills"),
          (33, "Tide Guide", "One soft curve and plain words"),
          (34, "Gentler Streak", "A mascot that explains privacy")]),
    "From these we took our honesty rules: a range instead of a death date, calm words for a serious topic, "
    "and a mascot who explains what is shared. " + STUDY,
    []))

pages.append(page(
    "Ideation", "Generated art: character sheets",
    img("12-generated-art-character-sheets.png"),
    "The reference art behind every sprite. We compared bear and human twins in one place, picked the bear "
    "with the Cal hat as Mochi, and fixed one canvas size and feet anchor so poses never jump.",
    [("Generated art page", F + "?node-id=0-1")]))

pages.append(page(
    "Ideation", "Reference sheets: one look for every pose",
    f'<div class="grid32">{img("40-ref-model-sheet-bear-cal-hat.png")}{img("41-ref-model-sheet-bear.png")}'
    f'{img("42-ref-model-sheet-human.png")}{img("43-ref-demographics-bear.png")}{img("44-ref-pose-sheet-1.png")}'
    f'{img("45-ref-room-topdown.png")}</div>',
    "Model sheets for the bear (with and without the Cal hat) and the human twin, front, side and back. Then the "
    "demographics lineup (ages, builds, glasses, a cane, a wheelchair), a pose sheet, and the room seen from above. "
    "Every sprite and screen was drawn to match these, so Mochi looks the same everywhere.",
    [("Character sheets", F + "?node-id=53-3"), ("Pose sheets", F + "?node-id=53-7"), ("Room", F + "?node-id=53-8")]))

# Prototyping
pages.append(divider(
    "Prototyping", "Clickable stories, built from native frames",
    "Approved screen sets were rebuilt in Figma as native auto-layout frames (no flattened screenshots) and wired "
    "into prototype flows that judges can click through.",
    ["Prototype flows: 3-minute story, Judge challenge, Ideas, Continuous voice (plus a 2-minute cut)",
     "Key product flows: Experiment with your twin, Ideas for you, the health score, hands-free voice",
     "Honesty built into the screens: rough-guide labels, failure states, and a Trust page",
     "Side-by-side checks that each Figma port matches the approved design"]))
pages.append(page(
    "Prototyping", "Prototype flow 1: the 3-minute story",
    img("02-3-minute-story-prototype-flow.png"),
    "Ten phone frames in demo order, each with a caption card for timing and data source. It doubles as a "
    "backup demo: if the phone fails, we present this flow.",
    [("Section", F + "?node-id=103-7"),
     ("Play prototype", PROTO + "?page-id=102%3A3&node-id=145-2921&starting-point-node-id=145%3A2921")]))
pages.append(page(
    "Prototyping", "Prototype flow 2: the judge challenge",
    img("05-judge-challenge-flow.png"),
    "The hard cases, ready to click: before and after, a tiny difference, no number, a rough-guide estimate, "
    "offline, and the outside AI being down. Every failure screen shows how to recover.",
    [("Section", F + "?node-id=121-63"),
     ("Play prototype", PROTO + "?page-id=102%3A4&node-id=136-10822&starting-point-node-id=136%3A10822")]))
pages.append(page(
    "Prototyping", "Experiment with your twin (17 frames)",
    f'<div class="stack">{img("07a-experiment-Y-1-to-Y-8.png")}{img("07b-experiment-Y-9-to-Y-17.png")}</div>',
    "The core feature: change sleep, weight, smoking or activity and see your twin's outcome side by side. "
    "It covers result states, a “tiny difference” case, a rough guide, and screens with no number when the "
    "data can't support one. An accessibility pass set 48pt targets and 17px minimum text.",
    [("Section", F + "?node-id=131-762")]))
pages.append(page(
    "Prototyping", "Prototype flow 3: Ideas for you",
    f'<div class="seq">{img("30a-ideas-flow-I2-6-home.png")}{img("30b-ideas-flow-I2-1-ideas.png")}{img("30c-ideas-flow-I2-3-another-idea.png")}{img("30d-ideas-flow-I2-2-detail.png")}</div>',
    "Home → today's idea → another idea → the idea's detail. Ideas are small and doable (a walk-and-talk, a "
    "kettle dance), each with an honest effect chip. Built with the new IdeaCard, EffectChip and StatusPill components.",
    [("Section", F + "?node-id=171-9055")]))
pages.append(page(
    "Prototyping", "Ideas for you: full section with states and notes",
    img("20-ideas-for-you-section.png"),
    "Every state is designed, not just the happy path: not for me (with undo), phrasing turned off, a server error, "
    "and large text. Note boards beside the screens record motion, VoiceOver order and which Mochi pose to use.",
    [("Section", F + "?node-id=171-9055")]))
pages.append(page(
    "Prototyping", "The health score, centred and honest",
    f'<div class="row r21"><div>{img("21-health-score-section.png")}</div><div>{img("28-scorecard-v3-component-set.png")}</div></div>',
    "0 is the middle of people your age and sex, and above 0 is healthier, so “+0.11” sits beside "
    "“Healthier than 58 of 100 people your age”. Left: the screens. Right: the ScoreCard component "
    "that every screen uses, with its variants.",
    [("Section", F + "?node-id=171-9059"), ("ScoreCard component", F + "?node-id=149-13165")]))
pages.append(page(
    "Prototyping", "Prototype flow 4: continuous voice",
    f'<div class="seq">{img("31a-voice-VC-1-speaking.png")}{img("31b-voice-VC-2-listening.png")}'
    f'{img("31c-voice-VC-3-thinking.png")}{img("31d-voice-VC-7-typing.png")}</div>',
    "Hands-free, like a phone call: Mochi speaks, listens, thinks, and the prototype loops on a 2.5-second timer. "
    "The teal ring shows only while the mic is open. “Type instead” opens typing (right). The section also has a "
    "VoiceOver tap mode and the voice consent screen.",
    [("Section", F + "?node-id=171-9063")]))
pages.append(page(
    "Prototyping", "Trust & honesty, designed in",
    img("06-trust-and-honesty.png"),
    "One page judges can check: model facts quoted exactly, observational not causal, status labels, privacy, "
    "and the emergency (911) screen.",
    [("Trust & honesty", F + "?node-id=128-58")]))
pages.append(page(
    "Prototyping", "Approved design → native Figma: side-by-side checks",
    f'<div class="stack">{img("25-compare-voice-preview-vs-figma.png")}{img("26-compare-ideas-a-preview-vs-figma.png")}{img("27-compare-ideas-b-preview-vs-figma.png")}</div>',
    "Each pair is the approved design (left) next to its Figma port (right). We used these to check that the port "
    "kept the copy, the Mochi poses and the layout.",
    []))

# Handoff
pages.append(divider(
    "Handoff", "One design system, shared by Figma and the app",
    "Variables, text styles and components give the Figma file and the Flutter app the same colours, type and "
    "spacing. The sprite library is named by its file path, so developers can find any asset directly.",
    ["47 variables (colour, space, radius) and 17 text styles",
     "Components with variants: ScoreCard, IdeaCard, EffectChip, StatusPill, ResultCard, LeverRow and more",
     "A 51-variant twin sprite set where each name is the Flutter asset path"]))
pages.append(page(
    "Handoff", "Design system page",
    f'<div class="row r9"><div>{local("ds_top.png")}</div><div>{local("ds_bot.png")}</div>'
    f'<div><div class="grid3">{img("29-effectchip-component-set.png")}{img("23-ideacard-component-set.png")}'
    f'{img("24-statuspill-component-set.png")}</div></div></div>',
    "Left two columns: the page's top and bottom halves, with colour, space and radius variables, text styles (Fredoka, Atkinson Hyperlegible) and the component "
    "sets. Right: the newest component sets, EffectChip, IdeaCard and StatusPill, built for the Ideas flow.",
    [("Design system", F + "?node-id=102-6"), ("Components", F + "?node-id=130-229")]))
pages.append(page(
    "Handoff", "Twin sprite library: 51 variants, named by file path",
    img("10-twin-sprite-component-set-51-variants.png"),
    "Type (bear or human) × look (default or Cal hat) × pose. The Figma component <code>twin/bear/pose/walk_side</code> "
    "exports to <code>app/assets/twin/bear/pose/walk_side.png</code> at 1×, 2× and 3×, so the handoff needs no "
    "lookup table.",
    [("Twin · Assets", F + "?node-id=52-2"), ("Component set", F + "?node-id=52-667")]))

# Code generation
code = html.escape("""// app/lib/ui/twin_assets.dart
/// The names mirror the Figma page "Twin · Assets": the component
/// `twin/bear/pose/walk_side` is `assets/twin/bear/pose/walk_side.png`.
/// Flutter picks the 2.0x/ and 3.0x/ variants automatically.

// app/assets/twin/manifest.json (one of 22 entries with a Figma component id)
{ "figmaComponentId": "52:35", "figmaTwinVariantId": "52:631",
  "use": "greet", "path": "assets/twin/bear/pose/wave.png",
  "anchor": { "x": 0.511, "y": 0.9646 } }""")
pages.append(divider(
    "Code", "From Figma components to the running app",
    "Claude Code and Codex agents wrote the Flutter app against the approved designs. Figma's part in the code is "
    "the sprite pipeline: every twin pose in the app is a Figma component export, tracked by its node id.",
    ["Figma node ids recorded in the app's asset manifest",
     "The same Mochi, from Figma, in the running app"]))
pages.append(page(
    "Code", "Figma node id → asset → Dart → screen",
    f'<div class="row r17"><div><pre>{code}</pre></div><div class="app">{img("app_mochi_crop.png")}'
    '<p class="small">Mochi in the running app (iOS simulator build), drawn from the Figma sprite library.</p></div></div>',
    "The manifest stores each sprite's Figma component id and feet anchor, so Mochi stands on the same floor line "
    "in every pose. The app screens were built in code from the approved designs, not generated from Figma.",
    [("Repo", "https://github.com/ViktorOsadsky/lifetwin")]))

# Slides
pages.append(page(
    "", "Figma Slides deck (required)",
    f'<div class="grid2 slides">{img("13-slides-01-title.png")}{img("14-slides-06-experiment.png")}'
    f'{img("15-slides-08-design-system.png")}{img("16-slides-09-process.png")}</div>',
    "Ten slides built in Figma Slides. Shown: the title, Experiment with your twin, the design system in numbers, "
    "and our process (Claude Design → review gate → Figma → Flutter).",
    [("Open the deck", SLIDES)]))

CSS = """
@page { size: 13.333in 7.5in; margin: 0; }
:root { --ink:#4a2f22; --muted:#7a6255; --cream:#fffaf0; --paper:#f7efe2; --teal:#2f8f83;
  --ideation:#e9a25f; --prototyping:#2f8f83; --handoff:#7b6bd6; --code:#c4577a; }
* { box-sizing: border-box; }
body { margin:0; font-family:'Atkinson Hyperlegible', system-ui, sans-serif; color:var(--ink); background:var(--paper); }
.page { width:13.333in; height:7.5in; padding:0.42in 0.55in 0.36in; page-break-after:always;
  display:flex; flex-direction:column; background:var(--paper); overflow:hidden; }
h1, h2, h3, .stage, .kicker { font-family:'Fredoka', system-ui, sans-serif; }
header { display:flex; align-items:center; gap:14px; margin-bottom:12px; }
h2 { font-size:26px; margin:0; font-weight:600; }
.stage { font-size:13px; font-weight:600; letter-spacing:.04em; text-transform:uppercase; color:#fff;
  padding:4px 11px; border-radius:999px; background:var(--muted); white-space:nowrap; }
.s-ideation { background:var(--ideation); } .s-prototyping { background:var(--prototyping); }
.s-handoff { background:var(--handoff); } .s-code { background:var(--code); }
.body { flex:1; min-height:0; display:flex; align-items:center; justify-content:center;
  background:#fff; border-radius:14px; padding:12px; box-shadow:0 1px 0 rgba(74,47,34,.12); }
.body > img { max-width:100%; max-height:100%; object-fit:contain; display:block; }
.row { display:flex; gap:16px; width:100%; height:100%; align-items:center; }
.row > div { flex:1; height:100%; display:flex; align-items:center; justify-content:center; min-width:0; }
.row img { max-width:100%; max-height:100%; object-fit:contain; display:block; min-width:0; }
.row > img { flex:1; height:100%; }
.r9 > div:nth-child(1), .r9 > div:nth-child(2) { flex:.75; } .r9 > div:nth-child(3) { flex:1.3; }
.stack { display:flex; flex-direction:column; gap:10px; width:100%; height:100%; justify-content:center; }
.stack img { width:100%; min-height:0; flex:1 1 0; height:0; object-fit:contain; }
.seq { display:flex; gap:14px; height:100%; justify-content:center; align-items:center; }
.seq img { height:100%; max-width:24%; object-fit:contain; border-radius:10px; }
.grid2 { display:grid; grid-template-columns:1fr 1fr; grid-template-rows:repeat(2,minmax(0,1fr)); gap:12px; width:100%; height:100%; align-items:center; justify-items:center; }
.grid3 { display:grid; grid-template-rows:repeat(3,minmax(0,1fr)); gap:12px; width:100%; height:100%; align-items:center; justify-items:center; }
.grid3 img { max-width:100%; max-height:100%; object-fit:contain; }
.grid32 { display:grid; grid-template-columns:repeat(3,1fr); grid-template-rows:repeat(2,minmax(0,1fr)); gap:12px; width:100%; height:100%; align-items:center; justify-items:center; }
.grid32 img { max-width:100%; max-height:100%; object-fit:contain; min-height:0; border-radius:8px; }
.refgrid { display:grid; grid-template-columns:repeat(6,1fr); grid-template-rows:repeat(2,minmax(0,1fr)); gap:10px 14px; width:100%; height:100%; }
.ref { display:flex; flex-direction:column; min-height:0; }
.ref .thumb { flex:1; min-height:0; display:flex; align-items:center; justify-content:center; background:#f6efe4; border-radius:10px; padding:6px; }
.ref .thumb img { max-width:100%; max-height:100%; object-fit:contain; border-radius:6px; }
.rname { font-family:'Fredoka'; font-weight:600; font-size:14.5px; margin:6px 0 1px; }
.rtake { font-size:12.5px; line-height:1.3; margin:0; color:var(--muted); }
.grid2 img { max-width:100%; max-height:100%; object-fit:contain; min-height:0; }
.slides img { border-radius:8px; box-shadow:0 0 0 1px rgba(74,47,34,.15); }
footer { margin-top:10px; font-size:15.5px; line-height:1.4; }
footer p { margin:0; } footer .links { margin-top:4px; font-size:13.5px; color:var(--muted); }
a { color:var(--teal); text-decoration:none; }
code { font-family:ui-monospace, Menlo, monospace; font-size:13.5px; background:#efe5d6; padding:1px 5px; border-radius:5px; }
pre { font-family:ui-monospace, Menlo, monospace; font-size:13px; line-height:1.5; background:#2b211c; color:#f5e9da;
  padding:18px 20px; border-radius:12px; white-space:pre-wrap; margin:0; width:100%; }
.app { flex-direction:column; gap:8px; } .app img { border-radius:12px; box-shadow:0 0 0 1px rgba(74,47,34,.15); }
.small { font-size:13px; color:var(--muted); margin:0; }
.divider { justify-content:center; padding-left:1in; padding-right:1.4in; }
.divider h1 { font-size:46px; margin:14px 0 10px; font-weight:600; }
.divider .stage { align-self:flex-start; font-size:15px; }
.divider .lede { font-size:21px; line-height:1.45; max-width:9.5in; margin:0 0 22px; }
.divider h3 { font-size:17px; color:var(--muted); margin:0 0 6px; font-weight:500; }
.divider ul { font-size:18px; line-height:1.6; margin:0; padding-left:22px; }
.d-ideation { border-left:18px solid var(--ideation); } .d-prototyping { border-left:18px solid var(--prototyping); }
.d-handoff { border-left:18px solid var(--handoff); } .d-code { border-left:18px solid var(--code); }
.cover { flex-direction:row; gap:28px; align-items:center; }
.cover-text { flex:1.05; } .cover-img { flex:1; height:100%; display:flex; align-items:center; }
.cover-img img { width:100%; border-radius:14px; box-shadow:0 2px 0 rgba(74,47,34,.15); }
.kicker { color:var(--teal); font-weight:600; letter-spacing:.05em; text-transform:uppercase; margin:0; font-size:15px; }
.cover h1 { font-size:44px; margin:6px 0 10px; line-height:1.1; font-weight:600; }
.cover .lede { font-size:17px; line-height:1.45; margin:0 0 16px; }
table { border-collapse:collapse; width:100%; font-size:15px; }
th { text-align:left; font-family:'Fredoka'; font-weight:600; color:var(--muted); border-bottom:2px solid #e3d5c2; padding:6px 8px; }
td { border-bottom:1px solid #eadfcf; padding:6px 8px; }
"""

doc = f"""<!doctype html><html><head><meta charset="utf-8"><title>LifeTwin Figma workflow</title>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Fredoka:wght@400;500;600&display=block" rel="stylesheet">
<style>{CSS}</style></head><body>{''.join(pages)}</body></html>"""
doc = doc.replace(f"file://{IMG}/app_mochi_crop.png", f"file://{APP}")
with open(OUT, "w") as f:
    f.write(doc)
print("pages:", len(pages))
