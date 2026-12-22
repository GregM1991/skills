#!/usr/bin/env bash
# Trust a device and share the vault with it. Safe to run again.
set -euo pipefail
id=${1:?usage: pair-device.sh <DEVICE-ID> <name>}
name=${2:?usage: pair-device.sh <DEVICE-ID> <name>}
[[ $id =~ ^([A-Z2-7]{7}-){7}[A-Z2-7]{7}$ ]] || { echo "Not a Syncthing device ID: $id" >&2; exit 1; }
st=$HOME/.local/bin/syncthing
"$st" cli config devices list | grep -qx "$id" || "$st" cli config devices add --device-id "$id" --name "$name"
"$st" cli config folders greg-vault devices list | grep -qx "$id" || "$st" cli config folders greg-vault devices add --device-id "$id"
echo "Shared greg-vault with $name"
