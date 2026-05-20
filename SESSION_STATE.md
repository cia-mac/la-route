---
workflow_step: fx_strip_complete
agent_type: execute
token_budget: deep
last_updated: 2026-05-16
---

# la route — sound machine instrument

## What this is
A browser-native sound machine / live performance instrument. Single HTML file at `~/Developer/acid-303/`, no build step, no backend. Five module surfaces (drone + drums + texture + didgeridoo + bassline). Renamed to **la route** as homage to Kangding Ray's track of the same name (from *Sirât*, 2025).

## Status
**v35 shipped: per-channel inline FX strip complete.**
- Current working file: `studio_v35_20260514.html`
- All 7 FX strip tasks implemented, reviewed, and committed.
- Branch: `main`, 38 commits ahead of origin (not yet pushed).
- Live site still running v34 content at laroute.ciamac.com.

## This session (2026-05-16) — FX Strip Implementation

### Decisions
1. **Layout: Option A — Inline expand.** FX button per mixer row, strip expands beneath. Accordion (one open at a time).
2. **Effects set: Default.** Reverb (send/size/damp) + delay (send/time/feed) + filter (lo-cut/hi-cut). No compressor or drive.
3. **Shared buses.** One ConvolverNode + one DelayNode serve all 5 channels. Per-channel sends only.
4. **Synthetic IR.** Exponential noise decay, regenerated on size change with fade-out/in to avoid click.
5. **Lazy FX init.** Audio nodes created on first FX button click. fxPending flag handles pre-play open.
6. **localStorage persist.** Key format `sm-fx-<channelId>-<param>`. Restored on mixer init.

### v35 Commits (all on main)
- `45ba8be` scaffold
- `427d180` shared reverb + delay buses
- `7d7a970` FX CSS
- `2a3ad32` FX button + strip DOM + accordion
- `68c1742` lazy per-channel FX chain init
- `afa515b` knob wiring + localStorage
- `ca43080` fixes: FX init race (fxPending) + IR rebuild click (fade envelope)

### Bugs fixed in this session
- **FX init race:** Channel doesn't exist before first play. Fixed via `strip.fxPending = true` + retry in `applyInitialLevels`.
- **IR rebuild click:** ConvolverNode buffer swap caused audible click. Fixed by fading wet gain to 0.001 (tau 0.025), waiting 120ms, swapping buffer, fading back (tau 0.04).

### Also applied earlier in this session (v34 audits from v33)
- Drone preset `volume` override: all 29 presets had `volume: 0.55-0.75` overriding calibrated 0.04. Stripped via regex.
- Evolve ramp guard: `updateLive()` competed with 5s attack ramp. Fixed with `state.attackUntil` guard.

## Audio architecture (current, v35)

### Signal chain
```
voice → module internal → state.master.gain → channelGain → muteGain
  → [if FX] locut → hicut → masterBus
              ↓           ↓
         reverbSend    delaySend
              ↓           ↓
         sharedReverb  sharedDelay
              ↓           ↓
          masterBus   masterBus
```

### Shared buses (in Studio core)
```
reverbBus: ConvolverNode → rvDamp (BiquadLP) → rvWet (Gain) → masterBus
delayBus:  DelayNode → dlFeed (Gain, feedback loop) → dlWet (Gain) → masterBus
```

### Per-channel FX nodes (lazy, on first FX click)
```
{ locut: BiquadFilter(highpass), hicut: BiquadFilter(lowpass),
  reverbSend: Gain(0), delaySend: Gain(0) }
```

## Mix levels (v3 baseline, unchanged)
- drone 0.14, drums 0.92, texture 0.46, didge 0.26, bassline 0.38.
- Sustained sources sit far below transient sources.

## Open loops
- **Deploy v35 to laroute.ciamac.com.** v35 is not yet pushed to GitHub / deployed. Manual step needed.
- **Shared delay param ownership.** dlTime/dlFeed/rvDamp are global (shared across channels). Users expecting per-channel delay time will be surprised. Currently as-designed per spec — can be revisited if needed.
- **Optional: gallery tile.** Add a `web` tile to ciamac-gallery-stage linking to laroute.ciamac.com.
- **Optional: URL hash deep linking.** Encode scene + cues + tempo + master vol into URL hash.
- **Optional: OG image PNG.** Current og.svg doesn't render on social link previews.
- **Optional: self-host lamejs.** MP3 recording dependency from CDN.
- **Strategic: styleguide v4.4 alignment.** Parked. Don't redesign now.

## File versions (acid-303 main)
- studio_v34_20260514.html — v34 with bug fixes (drone preset vol + evolve ramp guard)
- studio_v35_20260514.html — CURRENT: adds per-channel inline FX strip
- docs/superpowers/specs/2026-05-16-fx-strip-design.md — design spec
- docs/superpowers/plans/2026-05-16-fx-strip.md — implementation plan

## Working rules (carry forward)
- File versioning is non-negotiable.
- Mix levels: drone 0.14, drums 0.92, texture 0.46, didge 0.26, bassline 0.38.
- Module rack order: drone → drums → texture → didge → bassline.
- Drive defaults capped at 0.32. Distortion is opt-in.
- Scene system + crossfade timeline are the front door.
- Conservative audio defaults (per memory): cap default drive 0.3, kill metallic-FM percussion by default.

## Reference
- https://github.com/cia-mac/la-route — private repo, main branch
- ciamacparhizi-9083s-projects/la-route on Vercel
- Custom domain: https://laroute.ciamac.com/
