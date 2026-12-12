#!/bin/sh
# Run from the target repository, not the skill directory.
set -eu
staged=false
ref=HEAD
while [ "$#" -gt 0 ]; do
    case "$1" in
        --staged) staged=true ;;
        --ref=*) ref=${1#--ref=} ;;
        --) shift; break ;;
        -*) echo "Unknown option: $1" >&2; exit 2 ;;
        *) break ;;
    esac
    shift
done

git rev-parse --show-toplevel >/dev/null
if [ "$ref" = HEAD ] && ! git rev-parse --verify -q HEAD >/dev/null; then
    base=$(git hash-object -t tree /dev/null)
else
    base=$(git rev-parse --verify --end-of-options "$ref^{tree}")
fi
if [ "$staged" = true ]; then
    set -- --cached "$base" -- "$@"
else
    set -- "$base" -- "$@"
fi

exec git --no-pager --literal-pathspecs diff --no-color --no-ext-diff --no-textconv \
    --find-renames --unified=0 --inter-hunk-context=0 "$@"
