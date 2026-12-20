# Design Alignment Protocol

<!-- @spec FR-001: Global design alignment workflow — .specs/features/047-design-alignment-gate/spec.md#fr-001 -->

Use `livespec design-alignment compare` when normalized design and runtime contracts are available. For visual acceptance, read [the matched capture procedure](../review-led-delivery.md#approved-mockup-fidelity). A team can also compare approved and runtime captures manually during review.

| Verdict | Meaning | Exit code |
|---|---|---|
| `PASS` | Design and runtime support and inspected node properties align. | 0 |
| `FAIL` | Support matches and a compared node or property differs. | 1 |
| `BLOCKED` | An input is missing, invalid or incompatible with the other capture's support. | 2 |

## Normalized JSON inputs

Pass `--design <design.json> --runtime <runtime.json> --screen <id> --output-dir <reports>`. Use the same screen state and profile for both files. Provide a single object as shown below or a `screens` array whose entries contain an exact matching `id`. Include a `support` object and `nodes` array. Use each node's `id` or `name` for identity. The CLI loads these contracts directly. Design export and runtime extraction are performed by the project's chosen tooling.

```json
{
  "screen": "dashboard",
  "support": {
    "width": 393,
    "height": 852,
    "dpr": 3,
    "orientation": "portrait",
    "shape": "rectangular",
    "safe_area_top": 47,
    "header_height": 44,
    "decorative_shell": false
  },
  "nodes": [
    {
      "id": "dashboard.primary-action",
      "name": "PrimaryButton",
      "type": "button",
      "bounds": {"x": 24, "y": 120, "width": 180, "height": 44},
      "styles": {
        "fill": "#0066FF",
        "text_color": "#FFFFFF",
        "font_size": 14,
        "font_weight": 600,
        "padding": "12px 16px",
        "corner_radius": 6
      },
      "text": "Continue",
      "states": {"disabled": {"opacity": 0.5}}
    }
  ]
}
```

The comparator checks width, height, DPR, orientation, shape, top safe area, header height and decorative shell from the supplied `support` objects. For the visual review, record other profile settings and any relevant system chrome.

## Validator: Runtime Contract to Design Contract

The runtime capture comes from the active UI runner:

- Web: DOM/accessibility tree + computed styles + Playwright viewport.
- iOS/watchOS: accessibility tree + frame data + simulator device metadata.
- Android: UI hierarchy + device metadata.
- Tauri: WebView accessibility/DOM contract where available.

The validator compares:

- component/node identity (`id`, `name`, `type`)
- hierarchy and presence
- bounds (`x`, `y`, `width`, `height`)
- visual tokens (colors, typography, radius, padding, gap)
- text labels and icons
- states (`hover`, `focus`, `disabled`, `selected`, `loading`, `error`)
- responsive/device variant declared for the screen

## Acceptance Rules

- Fuzzy matching is not passing.
- Color variable aliases are acceptable only when the resolved value equals the approved design value.
- Spacing and bounds may use a documented ±1px tolerance.
- Missing states fail unless a platform-specific accessible alternative is documented.
- Support mismatches are `BLOCKED`, not warnings.
- Design/runtime divergence is `FAIL`, not a warning, when the command runs as a gate.

## Artifacts

A useful feature-local output layout is:

```text
.specs/features/NNN-feature/design-alignment/
├── <screen>.design.json
├── <screen>.runtime.json
├── <screen>.diff.json
├── <screen>.report.md
└── design-alignment.manifest.json
```

Link the actual verdict and report path in the review when you run the comparator. Keep the approved reference and matched capture accessible for direct inspection.
