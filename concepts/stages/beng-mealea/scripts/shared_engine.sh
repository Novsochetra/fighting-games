#!/bin/bash
# Which engine files taken from the sister missions have changed there since. It only reads: it
# writes nothing here and nothing in a sister's worktree.
#   shared_engine.sh              the names of what changed
#   shared_engine.sh -d           the same with their diffs, ours first, the sister's after it
#   shared_engine.sh -d boats     only the files with "boats" in their path
# A file taken as `bytes` shows just what the sister changed; one taken as `hunks` shows also what
# we left out of it on purpose (notes/shared-engine.md).
set -u

here=$(cd "$(dirname "$0")" && pwd -P)
ours=$(cd "$here/../../../.." && pwd -P)
game=apps/web/games/steel-and-dust-2
sisters=$(dirname "$ours")

diffs=no
if [ "${1:-}" = -d ]; then
  diffs=yes
  shift
fi
only=${1:-}

worktree_of() {
  case $1 in
    PD) echo "$sisters/vigilant-bardeen-a18cf5" ;;
    SPK) echo "$sisters/dreamy-khayyam-9f7b41" ;;
  esac
}

sha_of() { shasum "$1" 2>/dev/null | cut -d' ' -f1; }

changed=0
while read -r source how taken path; do
  case $path in *"$only"*) ;; *) continue ;; esac

  theirs=$(worktree_of "$source")/$game/$path
  mine=$ours/$game/$path
  if [ "$how" = bytes ] && [ "$(sha_of "$mine")" != "$taken" ]; then
    echo "OURS EDITED    $source $how $path"
  fi

  if [ "$(sha_of "$theirs")" = "$taken" ]; then
    continue
  fi

  changed=$((changed + 1))
  if [ ! -f "$theirs" ]; then
    echo "GONE THERE     $source $how $path"
    continue
  fi

  echo "CHANGED THERE  $source $how $path"
  if [ "$diffs" = yes ] && [ -f "$mine" ]; then
    diff -u "$mine" "$theirs"
  fi
done <"$here/shared_engine.txt"

echo "$changed changed since they were taken"
