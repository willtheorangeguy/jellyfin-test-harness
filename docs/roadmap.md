# Scope and limitations

## Compatibility

The pinned server identifies itself as Jellyfin 12.4.0. The reference interface is `net10.0 with Jellyfin 12.4.0 assemblies`. The registry advertises Linux targets `amd64 arm64`. The recorded run used x86_64 and the release workflow builds for Linux amd64. Other targets have no recorded validation here.

## Project isolation

Interactive source checkouts of this repository share the default Compose project on the same Docker engine. Their local credentials can differ. Running reset from one checkout can remove the other's volumes. Use automatic test names for parallel tests and [explicit release project names](deployment.md) for side-by-side inspection.

## Coverage boundary

The example targets Jellyfin 12.4.0. The v1.0.0 source tag predates the Linux SDK ownership fix on main. The published standalone image passed the release check. Review [configuration](configuration.md) before testing another release.
