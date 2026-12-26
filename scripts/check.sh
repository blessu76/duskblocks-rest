#!/bin/bash
# Green gate for duskblocks-rest — run before every commit. Exit 0 = green.
set -euo pipefail
cd "$(dirname "$0")/.."
echo "== 0/4 kit";   python3 scripts/kit_lock.py check
echo "== 1/4 unit tests"; python3 -m unittest discover -s tests -q
echo "== 2/4 build is up to date"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
rsync -a --exclude='.git' ./ "$tmp/"
python3 "$tmp/scripts/build.py" >/dev/null 2>&1
for f in $(git ls-files '*.html' sitemap.xml robots.txt llms.txt | grep -v '^404.html$'); do
  cmp -s "$f" "$tmp/$f" || { echo "$f is stale — run: python3 scripts/build.py"; exit 1; }
done
echo "== 3/4 static site checks"; python3 scripts/check_site.py
echo "== 4/4 geo check"; PYTHONPATH=vendor python3 -m ipe_web_kit.geocheck "$tmp" --config geo.json
echo "GREEN"
