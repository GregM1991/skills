#!/usr/bin/env bash
# Deploy the server's desktop connector into each participating profile's own skill root.
set -euo pipefail
umask 077
[[ $(hostname -s) == gm-home-server && $(id -un) == gm ]] || exit 2
cd /home/gm/.hermes
source_dir=skills/anki-desktop
for profile in family-compass health-coach homelab-ops passive-income-ideas professor; do
  root="profiles/$profile/skills"
  dest="$root/anki-desktop"
  [[ -d $root && $(realpath "$root") == "$PWD/$root" ]] || exit 2
  [[ ! -L $dest && ! -L $dest/scripts ]] || exit 2
  install -d -m 700 "$dest/scripts"
  install -m 700 "$source_dir/scripts/connect.py" "$dest/scripts/connect.py"
  install -m 600 "$source_dir/SKILL.md" "$dest/SKILL.md"
  printf 'Installed anki-desktop for %s\n' "$profile"
done
