# jellyfin integration harness

Run a disposable real server with synthetic media. Requires Docker Compose v2 or newer with Linux containers, Python 3.12 and Git. Use GNU Make or call Python directly. On Windows, mingw32-make works too.

```sh
make test
```

The native Orbit plugin queries ILibraryManager for a movie and an episode. The authenticated GET /Orbit/Inventory result must contain the exact server IDs, titles and marker. Discovery checks the GUID and version via /Plugins before and after restart. Removing the payload must leave indexing intact and return 404. The .NET 10 SDK runs in Docker and uses the pinned image's assembly references. Only Orbit.dll is deployed under /config/plugins/Orbit. Offline update checks may report DNS failures.

## Operation

| Make | Direct command | Purpose |
| --- | --- | --- |
| make up | python harness.py up | Build, generate media, start and provision dev |
| make seed | python harness.py seed | Reconcile and scan the running project |
| make test | python harness.py test | Fresh end-to-end scenario and automatic cleanup |
| make logs | python harness.py logs | Show allowlisted server event keywords |
| make down | python harness.py down | Stop dev and retain volumes |
| make reset | python harness.py reset | Delete only this project's volumes and generated state |
| make verify | python harness.py verify | Run two disposable tests concurrently |

Host UI on up: http://127.0.0.1:8096. Override UI_PORT to avoid conflicts. The fixed TCP relay publishes only loopback. Disposable tests publish no ports. Inside Compose use http://server:8096. Runtime traffic stays on the internal project network. Image and dependency downloads require internet access. Never mount your own library or configuration.

 The dev administrator is orbit. Its generated password is in the ignored runtime/dev/secret. Use only disposable credentials. Set KEEP_ON_FAILURE=1 to preserve a failed test. The printed project begins with jellyfinharness. Set HARNESS_PROJECT to its suffix (for example t0123456789) for logs and reset. Test names are disposable, so never reuse an existing stateful project name. Reports remain under reports/<suffix>. The log filter keeps event keywords only to avoid persisting URLs or credentials.

## Replace the reference

PowerShell from this checkout

```powershell
$env:PLUGIN_ARTIFACT = "../my-plugin/publish"
$env:TEST_HOOK = "reference/check.py"
python harness.py test
```

Supply a published DLL or clean directory with private dependencies only. The harness stops the server and replaces the staged payload. To build first, set PLUGIN_SOURCE to the neighboring checkout and BUILD_HOOK to a trusted shell command run there. PLUGIN_ARTIFACT is relative to this harness and must point to the resulting payload.

TEST_HOOK is a self-contained Python file copied into the isolated runner. Read SERVER_URL from the environment, /manifest.json for expected paths and /client/input.json for expected IDs and token. Exit nonzero on a failed assertion. A custom hook owns its checks and replaces the built-in controls. Unset overrides to restore the baseline.

## Compatibility and sources

Default image `jellyfin/jellyfin:12.4.20261026-211555@sha256:fea863d0cd9ec445985d9c75fc6ed64e38a1d2766cf0c250a33d553f4fc1b771`. Set SERVER_IMAGE to another full image reference for compatibility testing. Reset before switching versions. The adapter and build target are specific to net10.0 with Jellyfin 12.4.0 assemblies. Fixture generation uses digest-pinned mwader/static-ffmpeg 9.0.2-1 and ffprobe. See fixtures/manifest.json for the expected paths.

[Upstream reference](https://github.com/jellyfin/jellyfin/tree/v12.4). Jellyfin is GPL-2.0 and its official plugin template is GPL-3.0. No server binaries, database snapshots or external harness code are committed. See VALIDATION.md for tested coverage.

## GitHub releases

A pushed stable tag such as `v1.2.3` builds and tests the Linux amd64 harness image, pushes `ghcr.io/<owner>/jellyfin-test-harness:v1.2.3` using the workflow token, and creates or updates the GitHub release. The package path follows the actual repository name in lowercase. The release asset pins the pushed digest. The official media server is pulled separately.

Download **docker-compose.yml** into an empty directory. Docker Compose v2 with the wait command or newer is required. For a private package, sign in to GHCR with read access first. No .env file or source checkout is required. Run these commands in order and check that seed exits successfully.

```sh
docker compose up -d
docker compose wait seed
docker compose run --rm --no-deps check
```

Open http://127.0.0.1:8096 or set UI_PORT before starting. The password is generated locally in the auth volume. For interactive use only, read it with `docker compose run --rm --no-deps seed cat /secret`. Use `docker compose down` to stop or `docker compose down -v` to reset this sandbox. Use a different Compose project name for concurrent copies.

To test packaging locally from source, run `python release.py test jellyfin-test-harness:local`. This builds the image, runs the packaged scenario on a temporary Compose project, then removes its containers and volumes. The local image and dist/docker-compose.yml remain available.
