#!/bin/bash
set -euo pipefail

TEX_DIR="$(cd "$(dirname "$0")" && pwd)"
DST="${TEX_DIR}/agent-readable-web.pdf"
cd "${TEX_DIR}"

# Clean old build artifacts
rm -f agent-readable-web.aux \
      agent-readable-web.log \
      agent-readable-web.out \
      agent-readable-web.toc \
      agent-readable-web.nav \
      agent-readable-web.snm \
      agent-readable-web.synctex.gz \
      agent-readable-web.vrb \
      compile.log

# Compile with two passes (required for Beamer cross-refs)
echo "=== First pass ==="
pdflatex -interaction=nonstopmode agent-readable-web.tex > compile.log 2>&1 || true
echo "=== Second pass ==="
pdflatex -interaction=nonstopmode agent-readable-web.tex >> compile.log 2>&1 || true

# Purge intermediates
rm -f agent-readable-web.aux \
      agent-readable-web.log \
      agent-readable-web.out \
      agent-readable-web.toc \
      agent-readable-web.nav \
      agent-readable-web.snm \
      agent-readable-web.synctex.gz \
      agent-readable-web.vrb

# Verify output
if [ -f "${DST}" ]; then
  PAGES=$(pdfinfo "${DST}" 2>/dev/null | grep '^Pages:' | awk '{print $2}')
  BYTES=$(stat -c%s "${DST}" 2>/dev/null || stat -f%z "${DST}" 2>/dev/null)
  rm -f compile.log
  echo "OK: ${DST} — ${PAGES} pages, ${BYTES} bytes"
else
  echo "FAIL: PDF not found" >&2
  cat compile.log 2>/dev/null || true
  exit 1
fi
