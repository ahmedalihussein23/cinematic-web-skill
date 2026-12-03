# CinematicWeb

Create a story-led web page from a small, reviewable JSON brief. The standard-library generator outputs semantic HTML with three example narratives, local links, visible content when JavaScript is unavailable, and a reduced-motion path.

## Problem

“Cinematic” pages often add scroll hijacking, hidden content, or motion without a narrative purpose. This project keeps the story structure explicit and makes the generated first pass usable without a motion library.

## Included

- Agent Skill workflow for editorial narratives, product launches, and explanatory stories.
- Python generator with strict scene IDs, safe text escaping, and local-only action links.
- Three distinct manifests in `examples/`.
- A browser demo can be generated locally; the included HTML pages are generated from those manifests.
- Reduced-motion CSS and graceful no-IntersectionObserver behavior.

## Install

```bash
npx skills add ahmedalihussein23/cinematic-web-skill
```

To run the generator, use Python 3.10+; it has no third-party dependencies.

```bash
python3 scripts/cinematic_web.py examples/editorial.json /tmp/cinematic-editorial.html
```

Open the output file in a browser. For a project-specific result, copy an example manifest and replace its story with verified product content.

## Examples

| Manifest | Use |
|---|---|
| `examples/editorial.json` | Three-scene editorial story |
| `examples/product-launch.json` | Problem → demonstration → next step |
| `examples/energy-story.json` | Evidence-led scientific explanation |

## Compatibility

| Target | Status |
|---|---|
| Agent Skills format | Metadata and naming validated locally |
| skills CLI | Public Skills CLI install tested for Codex file placement; runtime behavior inside a live agent was not tested. |
| Codex / Claude Code / Cursor / Copilot / Gemini CLI | Format is portable; each runtime is not yet individually tested |
| Output page | Semantic HTML/CSS/JS; no UI framework or remote asset required |

## Competitive position

This is a narrow story-page generator, not a claim to outperform design systems or video tooling. Taste Skill publicly emphasizes art direction, reference images, and browser checks; Impeccable provides a broad design vocabulary and audit/polish workflows; HyperFrames authors rendered video as HTML. CinematicWeb contributes a dependency-free, input-validated page generator with three story structures and an explicit motion/accessibility contract. No head-to-head design-quality benchmark has been run.

## Tests

```bash
python3 -m unittest discover -s tests -v
python3 scripts/cinematic_web.py examples/editorial.json /tmp/cinematic-editorial.html
```

Tests cover escaped text, local-link validation, reduced-motion output, and all three story manifests. They do not establish visual quality across all browsers.

## Limits and license

The generator creates a static starting point; it does not generate photography, verify factual claims, render Three.js scenes, or measure animation frame rates. MIT licensed. Original implementation; competitor material is linked for context and not bundled.
