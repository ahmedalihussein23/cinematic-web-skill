# Cinematic motion contract

Use motion to explain hierarchy, causality, or continuity. Do not animate every section by default.

- Prefer opacity and transform for lightweight transitions; profile before making performance claims.
- Keep the static composition understandable and complete.
- Do not replace native scrolling with a custom scroll system unless the user requests it and the interaction is independently tested.
- Honor `prefers-reduced-motion: reduce` in CSS and JavaScript. Reveal content immediately in that mode.
- Keep focus order aligned with visual order; never move focus just because a scene entered the viewport.
- Test keyboard navigation and links at the same viewport sizes as pointer interactions.
- For large media or 3D, defer loading until needed and provide a low-motion or static alternative.
