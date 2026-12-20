# API

Orbit adds an authenticated inventory endpoint to the server. Use the runner's generated token to invoke it. Run the [packaged check](getting-started.md) to exercise the interface.

## Server requests

The internal base URL is `http://server:8096`. The runner sends a MediaBrowser Authorization header.

| Operation | Example from the baseline |
| --- | --- |
| `GET /System/Info/Public` | Read server status and version. |
| `POST /Users/AuthenticateByName` | Authenticate the generated orbit administrator. |
| `GET /Library/VirtualFolders` | Check for existing libraries before creating missing ones. |
| `POST /Library/Refresh` | Request a scan. |
| `GET /Users/{id}/Items` | Match movie and episode paths against the manifest. |
| `GET /Plugins` | Check Orbit 1.0.0.0 and its plugin ID. |
| `GET /Orbit/Inventory` | Return the Orbit-1 marker and Items map. |

## Expected result

Orbit queries ILibraryManager and maps each item GUID without hyphens to its indexed name. The harness compares this map against the authenticated user's item list. An empty TV library fails discovery even when the movie appears. This example uses the IDs from the checked-in validation record.

```json
{
  "Marker": "Orbit-1",
  "Items": {
    "ef98bbe69816155224861bf3ef392558": "Copper Bay - S01E01 - Lantern",
    "d7f0788bcdffea7e585fb08986f68d73": "Amber Orbit (2021)"
  }
}
```

Use the current [runner input](development.md) when writing an assertion. A successful HTTP response alone does not establish that the reference extension ran.
