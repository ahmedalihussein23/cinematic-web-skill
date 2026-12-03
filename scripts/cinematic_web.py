#!/usr/bin/env python3
"""Build a self-contained, accessible story-page first pass from JSON."""
from __future__ import annotations
import argparse
import html
import json
import re
from pathlib import Path

SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def validate(manifest: dict) -> None:
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be an object")
    for field in ("title", "summary", "scenes"):
        if field not in manifest:
            raise ValueError(f"missing {field}")
    for field in ("title", "summary"):
        if not isinstance(manifest[field], str) or not manifest[field].strip():
            raise ValueError(f"{field} must be non-empty text")
    if not isinstance(manifest["scenes"], list) or not manifest["scenes"]:
        raise ValueError("scenes must be a non-empty list")
    seen = set()
    for scene in manifest["scenes"]:
        if not isinstance(scene, dict):
            raise ValueError("each scene must be an object")
        for field in ("id", "heading", "body"):
            if not isinstance(scene.get(field), str) or not scene[field].strip():
                raise ValueError(f"scene requires non-empty {field}")
        if not SLUG.fullmatch(scene["id"]):
            raise ValueError(f"invalid scene id: {scene['id']}")
        if scene["id"] in seen:
            raise ValueError(f"duplicate scene id: {scene['id']}")
        seen.add(scene["id"])
        href = scene.get("href")
        if href is not None and (
            not isinstance(href, str)
            or not (href.startswith("#") or href.startswith("./") or href.startswith("/"))
            or href.startswith("//")
            or ":" in href
            or "\\" in href
            or any(ord(char) < 32 for char in href)
        ):
            raise ValueError("scene href must be a local path or fragment")
        for field in ("eyebrow", "action"):
            if field in scene and not isinstance(scene[field], str):
                raise ValueError(f"scene {field} must be text")


def render(manifest: dict) -> str:
    validate(manifest)
    title = html.escape(manifest["title"])
    summary = html.escape(manifest["summary"])
    scenes = []
    for index, scene in enumerate(manifest["scenes"], 1):
        label = html.escape(scene.get("eyebrow", f"Scene {index:02d}"))
        heading = html.escape(scene["heading"])
        body = html.escape(scene["body"])
        action = ""
        if scene.get("href") and scene.get("action"):
            action = f'<a class="scene-link" href="{html.escape(scene["href"], quote=True)}">{html.escape(scene["action"])}</a>'
        scenes.append(f'<section class="scene" id="{scene["id"]}" aria-labelledby="{scene["id"]}-title"><p class="eyebrow">{label}</p><h2 id="{scene["id"]}-title">{heading}</h2><p>{body}</p>{action}</section>')
    body = "\n".join(scenes)
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
  <meta name="description" content="{summary}"><title>{title}</title>
  <style>
    :root{{--ink:#f5f2eb;--muted:#b5b0a6;--surface:#171a1e;--accent:#f3a25b;--line:#3e4247;--measure:68rem;color-scheme:dark}}
    *{{box-sizing:border-box}} html{{scroll-behavior:smooth}} body{{margin:0;background:radial-gradient(ellipse at 76% 8%,#343638 0,transparent 45%),#101214;color:var(--ink);font:16px/1.6 system-ui,sans-serif}}
    a{{color:inherit}} a:focus-visible{{outline:3px solid var(--accent);outline-offset:4px}} .skip{{position:absolute;top:-5rem;left:1rem;background:#fff;color:#111;padding:.7rem;z-index:2}} .skip:focus{{top:1rem}}
    header,main,footer{{width:min(100% - 2rem,var(--measure));margin-inline:auto}} header{{min-height:85vh;display:grid;align-content:center;padding-block:6rem}} .eyebrow{{color:var(--accent);letter-spacing:.14em;text-transform:uppercase;font-size:.75rem;font-weight:700}} h1{{font-size:clamp(3rem,9vw,7rem);line-height:.98;letter-spacing:-.06em;max-width:12ch;margin:.25em 0}} header>p:last-child{{max-width:42rem;color:var(--muted);font-size:clamp(1rem,2vw,1.25rem)}}
    .scene{{min-height:70vh;border-top:1px solid var(--line);display:grid;align-content:center;padding:5rem clamp(1rem,8vw,8rem);max-width:55rem;margin-inline:auto}} h2{{font-size:clamp(2rem,5vw,4rem);line-height:1.05;letter-spacing:-.04em;max-width:16ch;margin:.25em 0}} .scene>p:not(.eyebrow){{max-width:40rem;color:var(--muted);font-size:1.1rem}} .scene-link{{display:inline-block;margin-top:1.2rem;color:var(--accent);font-weight:700}} footer{{border-top:1px solid var(--line);padding:2rem 0;color:var(--muted)}}
    @media(prefers-reduced-motion:no-preference){{.scene{{opacity:.88;transform:translateY(0);transition:opacity .5s ease,transform .5s ease}}.js-ready .scene{{opacity:.35;transform:translateY(1rem)}}.js-ready .scene.is-visible{{opacity:1;transform:none}}}}
    @media(max-width:40rem){{header{{min-height:75svh}}.scene{{min-height:58svh;padding:4rem .25rem}}}}
    @media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}*,*::before,*::after{{animation-duration:.01ms!important;animation-iteration-count:1!important;scroll-behavior:auto!important;transition-duration:.01ms!important}}}}
  </style>
</head>
<body><a class="skip" href="#story">Skip to story</a>
<header><p class="eyebrow">A story-led web page</p><h1>{title}</h1><p>{summary}</p></header>
<main id="story">{body}</main><footer>Generated with CinematicWeb. Review content, routes, and visual behavior before release.</footer>
<script>
  (()=>{{const scenes=[...document.querySelectorAll('.scene')];if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver'in window))return;document.documentElement.classList.add('js-ready');const observer=new IntersectionObserver(entries=>entries.forEach(e=>e.target.classList.toggle('is-visible',e.isIntersecting)),{{threshold:.18}});scenes.forEach(s=>observer.observe(s));}})();
</script></body></html>'''


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = json.loads(args.manifest.read_text(encoding="utf-8"))
    page = render(data)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding="utf-8")
    print(f"Wrote {args.output} ({len(data['scenes'])} scenes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
