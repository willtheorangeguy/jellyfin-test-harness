# Testing

Run the source suite from a clean shell to exercise setup, extension behavior and cleanup in one command.

```bash
python harness.py test
```

## What must pass

1. Build the fixture tools and start Jellyfin with fresh volumes.
2. Discover the expected media twice. The second seed must return the same data.
3. Verify the plugin ID and version, check the inventory, restart and repeat the checks.
4. Stop the server, remove the plugin, start and seed again. The same inventory request must now return HTTP 404.

## Evidence

The launcher writes `reports/<suffix>/result.json` and `events.log` before cleanup. Look for `"passed": true` and a negative control of `route returned 404`. The repository's `validation.json` is a recorded example from Jellyfin 12.4.0.

## Concurrency

```bash
python harness.py verify
```

This starts two separate test projects. Each gets its own media, credentials and state. Both must exit successfully. A replacement hook owns its assertions and skips the default control. See [troubleshooting](troubleshooting.md) to keep a failed run.
