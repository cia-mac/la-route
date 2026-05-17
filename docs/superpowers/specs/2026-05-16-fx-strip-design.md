# Per-Channel Inline FX Strip — Design Spec
**Date:** 2026-05-16
**Status:** Approved (autopilot)

## What We're Building

An inline FX strip per mixer channel. Clicking the FX button on any channel row expands a strip directly beneath it showing three effect blocks: reverb, delay, and filter. One channel open at a time (accordion). Each effect has 2–3 knobs. Effects are always active at zero-send/neutral; knobs control depth.

## Layout: Option A — Inline Expand

FX button added to each mixer row (after S, before ▶). Clicking toggles the strip. Clicking again, or clicking FX on a different channel, collapses the current strip. The strip animates open/closed with a short CSS transition.

## Effects Set: Default

Three blocks per channel, separated by vertical dividers:

**Reverb** (shared bus, per-channel send)
- `send` — 0 to 1, default 0. How much of this channel feeds the reverb bus.
- `size` — 0 to 1, default 0.5. Controls IR length (0.3s → 4s).
- `damp` — 0 to 1, default 0.4. Lowpass on reverb output; 0 = bright, 1 = dark.

**Delay** (shared bus, per-channel send)
- `send` — 0 to 1, default 0.
- `time` — 50ms to 800ms, default 375ms. DelayNode delayTime.
- `feed` — 0 to 0.75, default 0.3. Feedback gain.

**Filter** (per-channel insert, always in path)
- `lo-cut` — 20Hz to 800Hz, default 20Hz (off). Highpass filter.
- `hi-cut` — 2kHz to 22kHz, default 22kHz (off). Lowpass filter.

## Audio Architecture

### Shared Buses (created once in Studio core on ensureAudio())

```
reverbBus:  ConvolverNode (synthetic IR) → reverbDamp (BiquadLP) → masterBus
delayBus:   DelayNode → feedbackGain (loop) → delayWet (Gain) → masterBus
```

Reverb IR: stereo noise shaped with exponential decay. Regenerated when `size` changes (debounced 300ms to avoid audio glitches during knob sweep).

### Per-Channel FX Chain (created lazily on first FX open)

Before FX: `channelGain → muteGain → [analyser tap] → masterBus`
After FX:  `channelGain → muteGain → locut → hicut → [analyser tap] → masterBus`
           `hicut → reverbSend (Gain) → reverbBus.input`
           `hicut → delaySend (Gain) → delayBus.input`

Lazy init: on first FX button click for a channel, `muteGain.disconnect(masterBus)`, insert filter chain, reconnect, create sends. Store FX nodes in `strip.fx = { locut, hicut, reverbSend, delaySend, initialized: true }`.

### Why shared buses

One convolver and one delay node serve all 5 channels. Each channel controls how much it feeds those buses. CPU cost stays flat regardless of how many channels have reverb enabled.

## UI Components

### FX Button
- Added to each `mx-row` in `buildMixer()`, after the solo button.
- Class `mix-fx`. Active state class `on` when strip is open.
- Text: `FX`.

### FX Strip
- `div.fx-strip[data-fx-strip="<id>"]`, hidden by default (`display:none` or `max-height:0`).
- Opens with a 120ms ease transition on `max-height`.
- Three `.fx-block` divs, each with a `.fx-block-title` and a row of `.fx-knob-wrap` groups.
- Each knob: `input[type=range]` + `div.fx-val` label below.
- Knob range inputs use the existing studio slider CSS class `mix-fx-knob` (new, minimal style).

### Visual style
- Strip background: `var(--panel-2)`.
- Block title: `var(--accent)`, 8px uppercase.
- Knob track: `var(--line-2)` fill `var(--accent)`.
- Active send knob (> 0): border `var(--accent)`. Zero position: border `var(--muted-2)`.
- Dividers between blocks: 1px `var(--line)`.

## State Persistence
Knob values saved to `localStorage` per channel per knob on `input` event. Key format: `sm-fx-<channelId>-<param>`. Restored on mixer init.

## Files Changed
Single file: `studio_v35_20260514.html` (copy of v34).

## Out of Scope
- Master bus effects (separate feature).
- Per-channel compressor or drive (can add later).
- Tap-tempo for delay.
- Impulse response loading from file.
