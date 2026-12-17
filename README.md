# RePEc archives of CREST / ENSAE

Bibliographic metadata (ReDIF files) mirrored daily by [RePEc](http://repec.org/), published with GitHub Pages.

| Archive | Content | Page | RePEc check |
|---|---|---|---|
| `RePEc:adr` | Annals of Economics and Statistics | <https://crest-science.github.io/workingpapers/RePEc/adr/> | [adr](https://econpapers.repec.org/check/adr/) |
| `RePEc:crs` | CREST Working Papers | <https://crest-science.github.io/workingpapers/RePEc/crs/> | [crs](https://econpapers.repec.org/check/crs/) |

Only the metadata is here. Full texts stay on JSTOR (`adr`) and on crest.science (`crs`).

## Adding or correcting a publication

1. Add or edit a `.rdf` file in `RePEc/adr/anecst/` (one file per issue) or `RePEc/crs/wpaper/` (one file per year).
2. Commit to `main`. The index pages are rebuilt and the site is published automatically.
3. RePEc picks up the change within a day or two; errors show on the check pages above.

Keep the folder names, and the `<code>arch.rdf` and `<code>seri.rdf` file names: RePEc requires them.
Files are in Windows-1252 unless they start with a UTF-8 byte order mark; keep each file's encoding when editing.
A check of the syntax is available at <https://econpapers.repec.org/scripts/redifcheck.pl>.

To rebuild the two index pages locally: `python3 scripts/build_index.py`.
