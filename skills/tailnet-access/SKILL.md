---
name: tailnet-access
description: Connect to another tailnet machine or give Greg private access to a local HTML file, preview or web service.
---

Greg connects to the headless gm-home-server by SSH or WebSocket as gm. Give commands he can run directly there.

## Another machine

Read `~/vault/wiki/tailnet-machines.md` for the machine's role and login. Check the current SSH and Tailscale configuration for connection details. Greg authorizes work on gm-ubuntu within the current request without further confirmation.

## Private access

1. Use the existing private route if available. Otherwise bind to the Tailscale address or use a private Tailscale proxy to a loopback listener. Serve only the intended files. Keep access private to the tailnet.
2. For a service Greg will use, choose a process that survives the command. Record its lifetime and how to stop just that service. Preserve existing services and routes.
3. Verify the intended content through the actual Tailscale URL. A localhost response alone cannot confirm access. If verification fails, report the failure.
4. Give Greg the full verified URL, how long it will remain available and the stop command.
