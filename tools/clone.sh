#!/bin/bash
# usage: clone.sh owner/repo  -> data/benign/<owner>__<repo>  (shallow, no LFS smudge, symlinks as plain files)
set -u
repo="$1"; dest="/home/dev/work/jm-subnet-research/data/benign/${repo/\//__}"
[ -d "$dest" ] && { echo "exists $repo"; exit 0; }
GIT_LFS_SKIP_SMUDGE=1 GIT_TERMINAL_PROMPT=0 timeout 900 git -c core.symlinks=false -c core.hooksPath=/dev/null clone --quiet --depth 1 --no-recurse-submodules "https://github.com/$repo.git" "$dest" && echo "ok $repo $(du -sh "$dest" | cut -f1)" || echo "FAIL $repo"
