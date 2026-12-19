import json, os, time, urllib.request as http, urllib.parse as url
from pathlib import Path

root = os.environ["SERVER_URL"]
client = Path("/client")
headers = {}


def call(path, data=None, method=None):
    req = http.Request(
        root + path,
        None if data is None else json.dumps(data).encode(),
        {"Content-Type": "application/json", **headers},
        method=method,
    )
    with http.urlopen(req, timeout=10) as response:
        b = response.read()
        return json.loads(b) if b.startswith((b"{", b"[")) else b


def wait(label, fn, seconds=180):
    deadline = time.monotonic() + seconds
    error = "empty"
    while time.monotonic() < deadline:
        try:
            value = fn()
            if value:
                return value
        except Exception as e:
            error = type(e).__name__ + str(getattr(e, "code", ""))
        time.sleep(2)
    raise SystemExit(label + " failed " + error)


def save(expected, token=""):
    (client / "input.json").write_text(json.dumps(dict(expected=expected, token=token)))


headers["Authorization"] = (
    'MediaBrowser Client="Orbit", Device="Runner", DeviceId="orbit1", Version="1.0"'
)
password = Path("/secret").read_text()
info = wait(
    "bootstrap", lambda: (data := call("/System/Info/Public")).get("Version") and data
)
(client / "version").write_text(info["Version"])
if not info.get("StartupWizardCompleted"):
    call(
        "/Startup/Configuration",
        dict(
            UICulture="en-US", MetadataCountryCode="US", PreferredMetadataLanguage="en"
        ),
    )
    call("/Startup/User")
    call("/Startup/User", dict(Name="orbit", Password=password))
    call(
        "/Startup/RemoteAccess",
        dict(EnableRemoteAccess=False, EnableAutomaticPortMapping=False),
    )
    call("/Startup/Complete", {})
auth = call("/Users/AuthenticateByName", dict(Username="orbit", Pw=password))
token = auth["AccessToken"]
headers["Authorization"] += f', Token="{token}"'
libs = "/Library/VirtualFolders"
for name, kind in [("Movies", "movies"), ("TV", "tvshows")]:
    if not any(l["Name"] == name for l in call(libs)):
        opts = dict(
            PathInfos=[dict(Path="/media/" + name)],
            EnableInternetProviders=False,
            EnableRealtimeMonitor=False,
        )
        call(
            libs
            + "?name="
            + name
            + "&collectionType="
            + kind
            + "&refreshLibrary=false",
            dict(LibraryOptions=opts),
        )
call("/Library/Refresh", {})


def indexed():
    rows = call(
        "/Users/"
        + auth["User"]["Id"]
        + "/Items?Recursive=true&IncludeItemTypes=Movie,Episode&Fields=Path"
    )["Items"]
    if sorted(x["Path"] for x in rows) == sorted(
        "/media/" + p for p in json.load(open("/manifest.json"))
    ):
        return {x["Id"]: x["Name"] for x in rows}


save(wait("missing fixture", indexed, 300), token)
