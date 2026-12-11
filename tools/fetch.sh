#!/usr/bin/env bash
# usage: fetch.sh owner/repo path1 path2 ...   -> sparse download into 0_System/incoming/owner__repo
# Only downloads files. Never runs anything from the repository.
set -u
repo="$1"; shift
here="$(cd "$(dirname "$0")/.." && { pwd -W 2>/dev/null || pwd; })"
dest="$here/incoming/${repo%%/*}__${repo##*/}"
export GIT_LFS_SKIP_SMUDGE=1 MSYS_NO_PATHCONV=1
for t in 1 2 3; do
  rm -rf "$dest"
  if git -c core.longpaths=true -c core.symlinks=false clone -q --depth 1 --filter=blob:none --sparse "https://github.com/$repo" "$dest" 2>/dev/null \
     && git -C "$dest" -c core.longpaths=true sparse-checkout set --no-cone $(printf '/%s/ ' "$@") 2>/dev/null; then
    n=$(find "$dest" -name SKILL.md -not -path '*/.git/*' | wc -l)
    echo "OK $repo skills=$n"; exit 0
  fi
done
echo "FAIL $repo"
