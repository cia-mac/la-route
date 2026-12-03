---
workflow_step: jewel_console_checkpoint
agent_type: execute
token_budget: deep
last_updated: 2026-06-05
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
