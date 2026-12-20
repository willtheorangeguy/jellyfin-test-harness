# Troubleshooting

Start with `reports/<suffix>/result.json` in a source checkout. Check the phase and look for the first error in the terminal. The saved log contains allowlisted event keywords only.

## Capture a failure

```powershell
$env:KEEP_ON_FAILURE = "1"
python harness.py test
```

For a printed name such as `jellyfinharnesst0123456789`, select the suffix only. Review the output before resetting that project.

```powershell
$env:HARNESS_PROJECT = "t0123456789"
python harness.py logs
python harness.py reset
Remove-Item Env:HARNESS_PROJECT,Env:KEEP_ON_FAILURE
```

## The server starts but setup fails

If Linux cleanup reports PermissionError for Orbit.dll, update the source checkout to main after v1.0.0. The newer SDK build runs under your local UID. Offline update checks can also report DNS errors. Check the plugin route separately.

## Media is missing

Compare the generated paths against [the manifest](architecture.md). Run `python harness.py seed` against a running source sandbox to request another scan. In a release directory inspect `docker compose logs init seed` privately. A successful startup alone cannot confirm indexing.

## The extension check fails

A 404 belongs only in the removal phase. During the positive check inspect the deployed DLL and the GUID returned by the plugins endpoint. Restore the reference settings in a fresh shell to isolate failures in custom code.

## The UI port is occupied

Set `UI_PORT` before starting the stack. If another checkout uses the same Docker engine, review [project isolation](roadmap.md) first.
