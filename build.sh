#!/bin/sh
# Concatenates the source parts into the single self-contained page served by GitHub Pages.
set -e
cd "$(dirname "$0")"
cat src/01-shell.html src/02-engine.html src/03-lessons-c.html src/04-lessons-asm.html src/05-labs-demo.html src/06-ui.html > index.html
echo "index.html built ($(wc -c < index.html) bytes)"
