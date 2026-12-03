---
workflow_step: notrack_switch_live
agent_type: execute
token_budget: deep
last_updated: 2026-12-03
---
## 2026-12-03 EXIT - PostHog don't-count-me switch live (acid-303) (CLOSED)
Snapshot before this block: none (append only)

### Done
- [observed] Deployed la-route-bav869adm; the live page carries the ph-notrack switch.
- [observed] Pushed to GitHub (remote equals local after this block's commit).

### Previous pending
- done: IN FLIGHT 2026-12-03 notrack switch (deploy and push above).
- carried: every pending item of earlier blocks below stands.

### Pending / open
- Cia opens each site once with ?notrack=1 on each browser he uses (links in chat). The flag is per site and per browser; Safari may clear it after about 7 days without a visit.

### Operational notes
- The a.ciamac.com counter is separate and still counts his visits.

### Durable thought
none, reason: no new lesson.

### Repo state

Computed by `exit-stamp` at 2026-12-03T13:10:06-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `6eb8c96 PostHog: don't-count-me switch (?notrack=1 sets it, ?notrack=0 clears it)` (committed 2026-12-03)
- tree: **2 uncommitted change(s)**
- upstream: origin/main (ahead 1, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Task complete.

---

## 2026-12-03 IN FLIGHT - PostHog don't-count-me switch (acid-303)
Snapshot before this block: none (append only)

### Done
- [observed] Cia 2026-12-03: "Yes, add it" (a switch so his own visits stop counting). Every PostHog block in this lane: ?notrack=1 stores localStorage 'ph-notrack'=1 for this site, before_send then drops every event; ?notrack=0 removes it. Commit 6eb8c96. Node harness (fake browser) on every patched file: counted, blocked after ?notrack=1 and on the next visit, counted again after ?notrack=0.

### Previous pending
- carried: every pending item of the block below stands.

### Pending / open
- Deploy (gate asks), verify the switch on the live site, push.

### Operational notes
- The flag is per site (per origin) and per browser; Safari may clear it after about 7 days without a visit.

### Durable thought
none, reason: checkpoint only.

### Repo state

Computed by `exit-stamp` at 2026-12-03T13:03:01-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `6eb8c96 PostHog: don't-count-me switch (?notrack=1 sets it, ?notrack=0 clears it)` (committed 2026-12-03)
- tree: **1 uncommitted change(s)**
- upstream: origin/main (ahead 1, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Not stopped: checkpoint before a deploy (D-0226).

---

## 2026-12-03 EXIT - PostHog on every remaining live page (laroute) (CLOSED)
Snapshot before this block: none (append only)

### Done
- [observed] Cia 2026-12-03: "Add everything". 49 older studio pages patched, commit 9bd2b00.
- [observed] Deployed la-route-qh6yzlkax; 49/49 live with PostHog; / still on studio_v3; /SESSION_STATE.md 404.

### Previous pending
- done: IN FLIGHT 2026-12-03 deploy (second Done line).
- carried: every pending item of the earlier blocks below stands as written.

### Pending / open
- Push to the PUBLIC repo needs Cia's go.

### Operational notes
- The _pre_posthog snapshots made earlier today keep their pre-PostHog bytes on purpose; where served, they are the only pages without PostHog.

### Durable thought
none, reason: no new lesson beyond D-0735 and D-0955.

### Repo state

Computed by `exit-stamp` at 2026-12-03T11:21:32-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `9bd2b00 PostHog on the remaining live pages (older versions)` (committed 2026-12-03)
- tree: **2 uncommitted change(s)**
- upstream: origin/main (ahead 4, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Task complete: deployed and verified live.

---

## 2026-12-03 IN FLIGHT - PostHog on the remaining live pages (laroute)
Snapshot before this block: none (append only)

### Done
- [observed] Cia 2026-12-03: "Add everything". Every html file the live site serves (checked by fetching each one: HTTP 200 after redirects) that lacked PostHog now has it: 49 pages, commit 9bd2b00. The _pre_posthog snapshots from earlier today were left as they are.

### Previous pending
- carried: every pending item of the block below stands; this checkpoint touches none of them.

### Pending / open
- Deploy (gate asks), then verify on the live site.

### Operational notes
- none

### Durable thought
none, reason: checkpoint only.

### Repo state

Computed by `exit-stamp` at 2026-12-03T11:13:32-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `9bd2b00 PostHog on the remaining live pages (older versions)` (committed 2026-12-03)
- tree: **1 uncommitted change(s)**
- upstream: origin/main (ahead 4, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Not stopped: checkpoint before an outward-facing deploy (D-0226).

---

## 2026-12-03 EXIT - Recovered after the Mac loss; cookieless PostHog live (acid303) (CLOSED)
Snapshot before this block: none (append only)

### Done
- [observed] Recovered: cloned cia-mac/la-route to ~/Developer/acid-303; 378 of 384 live files matched; 6 live-only files SHA-1 verified; 5 committed (3e09387). PostHog on studio_v3_20260507.html and .vercelignore per D-0735 (c5531d5).
- [observed] Deployed la-route-qghnobaqj, Ready, aliased laroute.ciamac.com. Checked live: / and the studio page 200 with PostHog, array.js and /e/ requested, no ph_ storage; /SESSION_STATE.md, /.claude/launch.json, /README.md now 404 (D-0735 exposure closed).
- [observed] Cia's go in chat 2026-12-03: "add it to every single page", then "Recover".

### Previous pending
- carried: the IN FLIGHT block directly below and every pending item of the block beneath it stand as written, except the deploy, which is done (line above).

### Pending / open
- Push of 3e09387 and c5531d5 to cia-mac/la-route (PUBLIC) needs Cia's go; the recovered SESSION_STATE.md would become public there. The v37 switch is still its own go.
- Lane deploy gate (.claude/settings.json, D-0725) was not recovered with the folder; run bin/lane-hooks install before the next deploy.

### Operational notes
- PostHog: same project and init as ciamac.com (cookieless_mode always, person_profiles never, no recording, no surveys).

### Durable thought
none, reason: the lesson (Vercel file ids are SHA-1, recover by git clone first, overlay deployment files) is already in D-0955.

### Repo state

Computed by `exit-stamp` at 2026-12-03T10:47:12-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `c5531d5 Add cookieless PostHog to the live page; restore .vercelignore (D-0735)` (committed 2026-12-03)
- tree: **2 uncommitted change(s)**
- upstream: origin/main (ahead 2, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Task complete: recovered, patched, deployed and checked live.

---

## 2026-12-03 IN FLIGHT - PostHog deploy after recovery (acid303)
Snapshot before this block: none (append only)

### Done
- [observed] Cloned cia-mac/la-route (main e6829f0) to ~/Developer/acid-303; 378 of 384 live files (dpl_Cs9xUAQUF7rvVPgY6ovvgPDfwnDi) matched; the 6 others were downloaded, SHA-1 verified, 5 committed in 3e09387 (server.log stays gitignored). .vercelignore restored per D-0735 (.claude, .superpowers, SESSION_STATE*.md, *.lock, README.md): the next deploy stops serving the working notes.
- [observed] Cookieless PostHog added (same project and init as ciamac.com, Cia 2026-12-03: "add it to every single page", then "Recover"). Commit c5531d5.

### Previous pending
- carried: every pending item of the block below this one, unchanged; this checkpoint does not touch them.

### Pending / open
- Deploy: npx -y vercel --prod --yes from this folder (gate asks). Live page stays studio_v3 (vercel.json unchanged); v37 is still its own go. Push to cia-mac/la-route (PUBLIC) needs Cia's go.
- Verify live: PostHog script present and an event accepted.

### Operational notes
- Old Mac died 2026-11-19; this folder was recovered this session.

### Durable thought
none, reason: checkpoint only; the exit block decides.

### Repo state

Computed by `exit-stamp` at 2026-12-03T10:43:28-08:00. Do not edit by hand; re-run it.

- repo: `~/Developer/acid-303`
- branch: `main`
- HEAD: `c5531d5 Add cookieless PostHog to the live page; restore .vercelignore (D-0735)` (committed 2026-12-03)
- tree: clean
- upstream: origin/main (ahead 2, behind 0)
- merged into HEAD: none
- NOT merged into HEAD: none

### Why we stopped
Not stopped: checkpoint before an outward-facing deploy (D-0226).

---


# la route — sound machine instrument

## What this is
A browser-native sound machine / live performance instrument. Single HTML file at `~/Developer/acid-303/`, no build step, no backend. Five module surfaces (drone + drums + texture + didgeridoo + bassline). Named **la route** as homage to Kangding Ray's track of the same name (from *Sirât*, 2025).

## Status — REDESIGN CHECKPOINT (parked, return later)
**v37 shipped to the repo: la route reimagined as a "jewel console" instrument panel.**
- Current working file: `studio_v37_20260605.html`
- Committed + pushed to origin/main (`21c4d24` v36, `5cc3681` v37).
- **Live site NOT touched.** `vercel.json` still rewrites `/` → `studio_v3_20260507.html`. Deploying v37 is a separate, explicit-go step (Ciamac says stage → live; wait for go).
- This is a deliberate save point. Cia wants to come back and keep refining the look.

## This session (2026-06-05) — full visual reimagining

### The arc
Cia: "pull up la route, I want to redesign it" → scope = **full reimagining**.
1. **v36** — first pass: reimagined as a **broadcast vision-mixer** (generic switcher dialect). Sirât road = PGM monitor, scenes = cross-point source pads, crossfade = vertical T-bar, mixer = bus bank, quick-nav = source-select rail. Good idea, wrong dialect.
2. **v37** — realigned to Cia's *actual* design language after he said "use this aesthetic" and pointed at his open tabs. The references:
   - **Star Trek TOS control panels** (multicolored translucent jewel buttons on black)
   - **Grass Valley broadcast switchers** (illuminated button grids)
   - **THE KEY REFERENCE:** Cia's own mockup `~/Developer/cia-mac/docs/console-v2-mockup_v2.html` ("CIΛMΛC · CONSOLE v2, REV B"). v37 adopts its design tokens directly.

### v37 design system (the canon now)
- **Mono type** (`ui-monospace,'SF Mono'`) for all labels; engraved uppercase, `.2em` tracking. Wordmark keeps Cormorant (the one soft element — open question whether to switch to a mono nameplate).
- **Glossy jewel pushbuttons** for presets / PLAY ALL / REC: domed `radial-gradient` cap + gloss highlight `::after` + colored glow + 3D `0 4px 0` edge that depresses on `:active`. (Lifted from the mockup's `.pbtn`.)
- **Star Trek palette** mapped 1:1 onto the 6 preset `data-color`s: warm→amber, deep→cyan, bright→yellow, dark→white, driving→green, broken→red.
- **Jewel lamp dots** with metal bezel rings (`0 0 0 2.5px #0a0a0b, 0 0 0 3.5px #2c2d32`); scene active = red tally (on air).
- **Screw-corner panels**, **segmented LED meters** (repeating-gradient mask over `.fill`), **vignette**.
- Implemented as a layered theme block appended before `</style>` (the v36 block is still in the file underneath; the v37 block supersedes it via cascade — **flatten later** if desired).

### Architecture note (how the redesign stayed safe)
The whole reimagining is **shell only**. The audio engine (`Studio` IIFE + per-module sub-engines) is untouched. The redesign works by preserving every JS-bound element ID (`#sceneGrid`, `#mixerGrid`, `#tlCrossfade`, `#masterMeter`, etc.) and class name (`.scene-btn`, `.mix-row`, `button.btn[data-color]`, `.qn-*`) and re-skinning via CSS + a few variable overrides. Don't rename those hooks.

### Bugs fixed this session
- **Drone OUTPUT `volume NaN%`** — the v34 regex that stripped preset `volume` overrides also left the drone `params` default with no `volume` key → `params.volume` undefined → `NaN%` readout AND `state.master.gain = NaN` (silent module). Restored `volume: 0.7` (line ~4022). Matches the static HTML default and sibling modules; the mixer channel (0.08) keeps drone low in the mix.
- **Didge OUTPUT `volume NaN%`** — same cause. Restored `volume: 0.6` (didge params, line ~5851).
- Verified: 0 NaN readouts, 0 console errors on load and through a PLAY ALL play/stop cycle.

## Open loops (for the return visit)
- **Refine the look further (parked options):**
  - Wordmark → engraved mono nameplate (vs keep Cormorant).
  - Parameter sliders → proper console faders/pots (currently thin tracks + amber knobs, not yet jewel-panel).
  - Annunciator strip (from the mockup) — a row of warning tiles up top (which modules live / armed / recording).
  - Color the bus bank `/01–/05` + faders by module signal color.
  - Module titles (DRONE/DRUMS…) are still Cormorant italic — hybrid; could go full mono caps.
  - Flatten the v36+v37 layered theme into one clean block.
- **Deploy decision.** When Cia gives the go: update `vercel.json` rewrite to `studio_v37_…`, push, deploy via Vercel to laroute.ciamac.com.
- Carry-overs from v35: shared delay param ownership (global), optional gallery tile, URL-hash deep linking, OG PNG, self-host lamejs.

## Working rules (carry forward)
- **File versioning is non-negotiable.** Never overwrite; new `studio_vN_<date>.html` per pass. (v35 → v36 → v37.)
- Mix levels (mixer channel): drone 0.14, drums 0.92, texture 0.46, didge 0.26, bassline 0.38.
- Module rack order: drone → drums → texture → didge → bassline.
- Conservative audio defaults (per memory): cap default drive ~0.3, kill metallic-FM percussion by default, sustained sources sit below transients.
- Live deploy needs an explicit go-signal. "Ready" ≠ "deploy."

## File versions (acid-303 main)
- studio_v35_20260514.html — per-channel inline FX strip (last pre-redesign build)
- studio_v36_20260605.html — broadcast vision-mixer reimagining (first pass)
- studio_v37_20260605.html — **CURRENT: jewel console, aligned to CIΛMΛC Console mockup REV B**
- SESSION_STATE_v5_20260516.md — archived v35 state

## Reference
- https://github.com/cia-mac/la-route — private repo, main branch (v37 pushed)
- Aesthetic source: `~/Developer/cia-mac/docs/console-v2-mockup_v2.html` (CIΛMΛC Console REV B)
- ciamacparhizi-9083s-projects/la-route on Vercel · custom domain https://laroute.ciamac.com/ (still old content)

---

## READY FOR REVIEW — 2026-06-12

Verification agent: exec-handoff session, Sonnet 4.6, authorized by Ciamac 2026-06-12.

### Step 1: Structural verification of studio_v37_20260605.html

**HTTP check**
- Served via python3 http.server on port 7373
- GET /studio_v37_20260605.html → HTTP 200, 379,279 bytes (non-trivial)

**JS-bound hooks (audio engine anchors)**
- `#sceneGrid`: 1 occurrence — PRESENT
- `#mixerGrid`: 1 occurrence — PRESENT
- `#tlCrossfade`: 1 occurrence — PRESENT
- `#masterMeter`: 1 occurrence — PRESENT
- `.scene-btn`: 33 occurrences — PRESENT
- `.mix-row`: 17 occurrences — PRESENT
- `button.btn[data-color]` (data-color attr): 131 occurrences — PRESENT
- `.qn-*` (class="qn-): 9 occurrences — PRESENT

**Audio engine**
- AudioContext / webkitAudioContext: 4 occurrences — PRESENT
- Studio IIFE: 1 occurrence — PRESENT

**Relative asset references**
- `/favicon.svg` — EXISTS in repo
- `/favicon.ico` — MISSING (`rel="alternate icon"`, fallback only; primary SVG icon exists; no audio impact)

**Note:** Cannot verify audio engine behavior headlessly. All structural anchors confirmed intact; actual audio output requires a browser with WebAudio.

**JS syntax check**
- 1 inline script block found
- node --check: PASS (no parse errors)

### Step 2: Staged vercel.json rewrite

Change: `studio_v3_20260507.html` → `studio_v37_20260605.html`
Status: UNCOMMITTED (working tree only — `git status --short` shows ` M vercel.json`)

Exact diff:
```
-    { "source": "/", "destination": "/studio_v3_20260507.html" }
+    { "source": "/", "destination": "/studio_v37_20260605.html" }
```

### One-command deploy step (on Ciamac go)

```
git add vercel.json && git commit -m "deploy: point / to studio_v37_20260605.html" && git push
```
Vercel will auto-deploy from the main branch push. No Vercel CLI needed.

### Overall: READY
