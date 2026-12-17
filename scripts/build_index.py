#!/usr/bin/env python3
"""Write one index.html per RePEc archive, linking to every .rdf/.redif file.

GitHub Pages has no directory listing, and RePEc's robot only finds files that
are linked from an HTML page. Run from anywhere: python3 scripts/build_index.py
"""
import html
from pathlib import Path
from urllib.parse import quote

ARCHIVES = {
    "adr": "Annals of Economics and Statistics",
    "crs": "CREST Working Papers",
}
REPEC = Path(__file__).resolve().parent.parent / "RePEc"

for code, name in ARCHIVES.items():
    archive = REPEC / code
    files = [p.relative_to(archive).as_posix()
             for p in archive.rglob("*") if p.suffix in (".rdf", ".redif")]
    files.sort(key=lambda f: ("/" in f, f))
    for required in (f"{code}arch", f"{code}seri"):
        if not {f"{required}.rdf", f"{required}.redif"} & set(files):
            raise SystemExit(f"{archive}: {required}.rdf is missing")

    links = "\n".join(f'<li><a href="{quote(f)}">{html.escape(f)}</a></li>' for f in files)
    title = html.escape(f"{name} (RePEc:{code})")
    (archive / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
</head>
<body>
<h1>{title}</h1>
<p>RePEc archive: bibliographic metadata files in ReDIF format.</p>
<ul>
{links}
</ul>
</body>
</html>
""", encoding="utf-8")
    print(f"{code}: {len(files)} files linked")
