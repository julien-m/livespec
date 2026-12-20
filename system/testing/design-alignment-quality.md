# Design Alignment Quality Contract

<!-- @spec FR-001: Global design alignment workflow — .specs/features/047-design-alignment-gate/spec.md#fr-001 -->

Compare an approved reference with the running product at matching support settings. The optional JSON comparator returns `BLOCKED` for mismatches in the support fields it checks. Read [the normalized inputs](design-alignment.md#normalized-json-inputs) for those fields.

## Mandatory Support Parity

- **same frame size**: mockup frame width and height equal the target simulator/browser export.
- **same DPR/scale**: Approved export and runtime capture agree on pixel ratio.
- **same orientation**: portrait/landscape must match.
- **same safe-area**: top/bottom/left/right insets match the simulator/browser target.
- **same header/status bar**: header height, visible system time, status indicators, and top content Y align.
- **same shape**: rectangular viewport if the simulator exports a rectangle.
- **no decorative shell**: no device casing, extra rounded corner mask, shadow, or bezel unless the runtime export contains it.
- **same fonts**: required fonts installed or documented platform aliases resolved.
- **deterministic data**: timestamps, network data, avatars, animation frames, and random values are frozen or masked.
- **animations disabled**: transitions/keyframes are disabled except for explicit animation tests.

## Failure Semantics

| Problem | Verdict |
|---|---|
| Missing or unreadable normalized design contract | `BLOCKED` |
| Missing runtime contract | `BLOCKED` |
| Frame/DPR/safe-area/header/shape mismatch | `BLOCKED` |
| Missing runtime component | `FAIL` |
| Token/layout/text/state mismatch | `FAIL` |
| All support and component checks aligned | `PASS` |

## Recovery Guidance

For `BLOCKED`, fix the capture setup before judging UI quality:

- export the approved reference with the correct target frame
- remove decorative device shells
- use the same simulator/device profile
- align safe-area/header settings
- install fonts or configure documented aliases
- regenerate the runtime contract

For a material mismatch, correct and recapture the running implementation, or record the user’s bounded exception. The approved reference and the regression baseline have separate revision histories.
