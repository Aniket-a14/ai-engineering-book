#!/usr/bin/env bash
set -euo pipefail
root=$(mktemp -d)
trap 'git -C "$root/main" worktree remove -f "$root/worker" >/dev/null 2>&1 || true; git -C "$root/main" worktree remove -f "$root/reviewer" >/dev/null 2>&1 || true; rm -rf "$root"' EXIT
git init -q "$root/main"
git -C "$root/main" config user.email reader@example.test
git -C "$root/main" config user.name Reader
echo 'status: planned' > "$root/main/PLAN.md"
git -C "$root/main" add . && git -C "$root/main" commit -qm start
for branch in worker reviewer; do git -C "$root/main" worktree add -qb "$branch" "$root/$branch"; done
echo 'status: implemented' > "$root/worker/PLAN.md"
git -C "$root/worker" commit -qam implementation
echo 'status: reviewed' > "$root/reviewer/PLAN.md"
git -C "$root/reviewer" commit -qam review
git -C "$root/main" merge -q worker
if git -C "$root/main" merge reviewer >/dev/null 2>&1; then exit 1; fi
echo 'Conflict reproduced: PLAN.md'
echo 'status: implemented; review: passed' > "$root/main/PLAN.md"
git -C "$root/main" add PLAN.md && git -C "$root/main" commit -qm integrated
if [ -z "$(git -C "$root/main" status --short)" ]; then echo 'repository status: clean'; fi
echo 'Integrated both changes after review'
