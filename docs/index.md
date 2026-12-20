# Jellyfin Test Harness

Test a native Jellyfin plugin against a movie and a TV episode. Use the packaged check to inspect a working example or run the source suite before changing your own plugin.

## Key features

- Match both the movie and episode before and after a restart.
- Generate an H.264 movie and TV episode with FFmpeg.
- Replace the native payload and its assertions from a source checkout.
- Run two disposable projects concurrently with `python harness.py verify`.

## Quick start

From a [prepared source checkout](installation.md), run the baseline.

```bash
python harness.py test
```

Orbit queries ILibraryManager and maps each item GUID without hyphens to its indexed name. The harness compares this map against the authenticated user's item list. An empty TV library fails discovery even when the movie appears.

## Where to next

<div class="wt-grid" markdown>

[:material-rocket-launch: **Getting started**<br>Run the published example](getting-started.md){ .wt-card }

[:material-tune: **Configuration**<br>Choose a port, build or project](configuration.md){ .wt-card }

[:material-code-tags: **Extension development**<br>Substitute your own code](development.md){ .wt-card }

[:material-test-tube: **Testing**<br>Interpret a failed control](testing.md){ .wt-card }

</div>

## Support

Check [troubleshooting](troubleshooting.md) before [opening an issue](https://github.com/willtheorangeguy/jellyfin-test-harness/issues). Remove credentials and private URLs from evidence.
