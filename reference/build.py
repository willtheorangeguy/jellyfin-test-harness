from pathlib import Path
import os, subprocess as sp, shutil

out = Path("runtime/build") / os.environ["RUN"]
out.mkdir(parents=True, exist_ok=True)
src = out.parent / (out.name + "-src")
shutil.copytree("reference", src, dirs_exist_ok=True)

image = os.getenv(
    "SERVER_IMAGE",
    "jellyfin/jellyfin:12.4.20261026-211555@sha256:fea863d0cd9ec445985d9c75fc6ed64e38a1d2766cf0c250a33d553f4fc1b771",
)
cid = sp.check_output(["docker", "create", image], text=True).strip()
try:
    (src / "refs").mkdir(exist_ok=True)
    for lib in [
        "MediaBrowser.Common",
        "MediaBrowser.Model",
        "MediaBrowser.Controller",
        "Jellyfin.Data",
        "Jellyfin.Database.Implementations",
    ]:
        sp.run(
            ["docker", "cp", cid + ":/jellyfin/" + lib + ".dll", str(src / "refs")],
            check=True,
        )
finally:
    sp.run(["docker", "rm", cid])
# Keep bind-mounted build outputs removable by the Linux checkout owner.
identity = []
if hasattr(os, "getuid"):
    identity = [
        "--user",
        f"{os.getuid()}:{os.getgid()}",
        "--env",
        "HOME=/tmp",
        "--env",
        "DOTNET_CLI_HOME=/tmp",
    ]
sp.run(
    [
        "docker",
        "run",
        "--rm",
        *identity,
        "-v",
        str(src.resolve()) + ":/src",
        "-w",
        "/src",
        "mcr.microsoft.com/dotnet/sdk:10.0@sha256:75e4e163eab3277548a21815b44d3ac4aef3ecfd86150ab7543ba9074555dc2e",
        "dotnet",
        "build",
        "-c",
        "Release",
    ],
    check=True,
)
shutil.copy2(src / "bin/Release/net10.0/Orbit.dll", out)
