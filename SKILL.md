---
name: cinematic-web
description: Build or revise cinematic, story-led websites with purposeful scene pacing, expressive but accessible motion, and responsive fallbacks. Use for editorial narratives, product launches, portfolio stories, and scroll-based landing pages; use a conventional UI workflow for data-dense dashboards or forms.
---

# Cinematic Web

Create a clear narrative first, then add motion only where it improves the user's understanding or sense of progression.

## Workflow

1. Inspect the existing app, its routes, content, design tokens, and interactions. Preserve working behavior and established identity unless the user requests a redesign.
2. Define a short story arc: opening promise, supporting scenes, evidence or demonstration, and one next action. Keep each scene focused on one message.
3. Choose the least complex rendering approach that satisfies the brief. Use semantic HTML and CSS first; add the project's existing motion library only when it materially helps. Do not install Three.js, GSAP, or another dependency without checking the project and explaining why it is needed.
4. If the user wants a new static first pass, use `scripts/cinematic_web.py` with one of the manifests in `examples/`. It creates a self-contained HTML file with escaped content, semantic sections, an intersection-based reveal, and reduced-motion rules.
5. Check the implementation at a narrow and wide viewport. Confirm scene order, headings, focus, links, contrast, overflow, and the reduced-motion path. Run the project's build and tests.
6. Report the actual checks and remaining browser/runtime limits. Do not call the sample a production benchmark.

## Boundaries

- Do not copy a reference site's proprietary assets, wording, or exact layout. Use only references the user may use.
- Avoid scroll hijacking, forced smooth scrolling, auto-playing sound, and motion that blocks navigation.
- Keep content visible when JavaScript or IntersectionObserver is unavailable.
- Keep navigation and primary actions usable without pointer hover.

See [references/motion-contract.md](references/motion-contract.md) for implementation rules and [examples/](examples/) for three distinct story manifests.
