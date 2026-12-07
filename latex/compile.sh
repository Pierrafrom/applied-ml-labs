#!/usr/bin/env bash
# Compile one assignment report with the shared cours-latex Docker image.
#
# Local tool: the report sources (report/main.tex, figures, tables) are git-ignored,
# so this only works where they exist (the author's machine), not on a fresh clone.
#
# Usage:  latex/compile.sh <inl1|inl2|inl3> [variant]
#         variant: optional suffix, compiles main_<variant>.tex to ..._<variant>.pdf
# Env:    GROUP_ID  real group id used in the output name (default: 1)
#
# Output: <assignment>/report/DVA263_INLx_<GROUP_ID>.pdf, the name the brief
# requires. Warns when the PDF exceeds the 4-page limit.
set -euo pipefail

IMAGE="cours-latex:latest"
PAGE_LIMIT=4

if [[ $# -lt 1 || $# -gt 2 || ! $1 =~ ^inl[123]$ ]]; then
  echo "Usage: $0 <inl1|inl2|inl3> [variant]" >&2
  exit 2
fi

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
assignment_dir="$(cd "$repo_root" && echo ${1}-*/)"
assignment_dir="${assignment_dir%/}"
jobname="DVA263_${1^^}_${GROUP_ID:-1}"
source_file="main.tex"
if [[ $# -eq 2 ]]; then
  jobname="${jobname}_$2"
  source_file="main_$2.tex"
fi

if ! docker image inspect "$IMAGE" >/dev/null 2>&1; then
  echo "Image '$IMAGE' not found locally." >&2
  echo "Build it once: docker build -t $IMAGE <path-to-claude-code-config>/docker/latex/" >&2
  exit 1
fi

docker run --rm --user "$(id -u):$(id -g)" \
  -v "$repo_root:/workspace" -w "/workspace/$assignment_dir/report" \
  -e TEXINPUTS=/workspace/latex//: \
  "$IMAGE" \
  latexmk -r /workspace/latex/latexmkrc -jobname="$jobname" \
    -halt-on-error "$source_file"

pages="$(docker run --rm --user "$(id -u):$(id -g)" -v "$repo_root:/workspace" \
  "$IMAGE" pdfinfo "/workspace/$assignment_dir/report/$jobname.pdf" | awk '/^Pages:/ {print $2}')"
echo "$assignment_dir/report/$jobname.pdf: $pages page(s)"
if (( pages > PAGE_LIMIT )); then
  echo "WARNING: $pages pages, the limit is $PAGE_LIMIT." >&2
  exit 3
fi
