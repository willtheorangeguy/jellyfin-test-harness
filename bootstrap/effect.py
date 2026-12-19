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


info = json.load(open("/client/input.json"))
headers["Authorization"] = (
    'MediaBrowser Client="Orbit", Device="Runner", DeviceId="orbit1", Version="1.0", Token="'
    + info["token"]
    + '"'
)


def check():
    obj = call("/Orbit/Inventory")
    assert any(
        x["Id"].replace("-", "") == "017af65715ad4e539b616adf0e8954a1"
        and x["Version"] == "1.0.0.0"
        for x in call("/Plugins")
    )
    assert obj["Marker"] == "Orbit-1"
    assert obj["Items"] == info["expected"]
    return True


if __name__ == "__main__":
    wait("missing plugin effect", check, 60)
