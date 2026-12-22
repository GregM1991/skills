# Vault sync

Path: Obsidian on the Pixel ↔ Syncthing-Fork on the Pixel ↔ Tailscale ↔ Syncthing on `gm-home-server` ↔ `/home/gm/vault`.

`gm-ubuntu` holds a second copy at `/home/greg-martin/vault`. It runs the same binary, user service, and settings, and connects to `gm-home-server` only.

The server runs the upstream Syncthing v2 binary at `~/.local/bin/syncthing` as the user service `syncthing`. It listens on `tcp://100.87.53.41:22000` only. Global discovery, local discovery, relays, NAT traversal and usage reports are off, so a device must hold the server address and must connect first. The GUI is on `127.0.0.1:8384` only. The folder ID is `greg-vault`.

## Add a device

1. On the device, add the server with the device ID from `syncthing device-id` and the address `tcp://100.87.53.41:22000`.
2. On `gm-home-server`, run `~/.agents/skills/obsidian/scripts/pair-device.sh <DEVICE-ID> <name>`.
3. On the device, accept the folder `greg-vault`.

The device is paired when `syncthing cli show connections` reports `"connected": true` for it.

On Android, use Syncthing-Fork (Google Play or F-Droid), give it unrestricted battery use, and put the folder in shared storage, such as `Documents/vault`. Then open that folder in Obsidian as an existing vault.

## Faults

Read `journalctl --user -u syncthing -n 50` and `syncthing cli show connections`. When the phone is offline, check Tailscale on the phone, then the Syncthing-Fork battery setting.

## Recover an old version

Syncthing keeps versions for one year in `/home/gm/vault/.stversions`, only for changes that came from another device. For changes made on the server, use the nightly restic backup of `/home`.
