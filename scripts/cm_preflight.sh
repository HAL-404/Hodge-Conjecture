#!/usr/bin/env bash
# Read-only: do not install tools, mutate upstream or compile untrusted proofs.
set -eu
pin=25d68c071b4859f800ddbe07a3d51f37830104d2
upstream="${1:-/workspaces/Agent_X/math}"
export PATH="$HOME/.elan/bin:$PATH"
printf 'Pinned upstream: %s\n' "$pin"
printf 'Requested path:  %s\n' "$upstream"
printf '\nStorage:\n'
df -h /workspaces 2>/dev/null || df -h .
printf '\nTools:\n'
for tool in elan lean lake comparator landrun lean4export systemd-run; do
  if command -v "$tool" >/dev/null; then
    printf '%s: %s\n' "$tool" "$(command -v "$tool")"
  else
    printf '%s: MISSING\n' "$tool"
  fi
done
if command -v systemctl >/dev/null; then
  printf 'User systemd state: '
  systemctl --user is-system-running 2>&1 || true
fi
if ! git -C "$upstream" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  printf '\nNo upstream clone at requested path. Do not clone blindly; check the existing Agent_X Codespace.\n'
  exit 0
fi
head="$(git -C "$upstream" rev-parse HEAD)"
printf '\nUpstream head: %s\n' "$head"
if [ "$head" != "$pin" ]; then
  printf 'PIN MISMATCH: choose a clean checkout of the intended revision before verification.\n'
  exit 0
fi
printf '\nLean toolchain:\n'
cat "$upstream/lean/lean-toolchain"
printf '\nComparator configuration:\n'
cat "$upstream/lean/ComparatorChallenges/HodgeConjectureCMAbelianVarieties/main.json"
printf '\nExisting dependency cache:\n'
if [ -d "$upstream/lean/.lake" ]; then
  du -sh "$upstream/lean/.lake"
else
  echo 'No .lake cache.'
fi
printf '\nPreflight only; no proof checked. Review trusted challenge dependencies and sandbox prerequisites before running Comparator.\n'
