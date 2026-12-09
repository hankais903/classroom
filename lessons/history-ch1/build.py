"""Inline the cat sprites into the lesson page.

Usage: python3 lessons/history-ch1/build.py  ->  lessons/history-ch1/dist/history-ch1.html
"""
import base64, json, pathlib

HERE = pathlib.Path(__file__).parent
CATS = HERE.parent.parent / "flat" / "assets"
poses = ["front", "happy", "surprised", "jump", "walk", "wave"]
cats = {p: "data:image/webp;base64," + base64.b64encode((CATS / f"cat_{p}.webp").read_bytes()).decode() for p in poses}
html = (HERE / "src.html").read_text(encoding="utf-8").replace("/*CATS*/{}", json.dumps(cats))
out = HERE / "dist" / "history-ch1.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
print(out, f"{out.stat().st_size / 1024:.0f} KB")
