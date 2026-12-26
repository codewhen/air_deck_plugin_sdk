# AirDeck PC plugins — API v2

Plugins contribute Stream Deck actions using the same public SDK whether bundled or community-authored. They may call permission-controlled capabilities and provide namespaced capabilities for other plugins. Dedicated mobile plugin layouts are not included yet.

```json
{
  "id": "com.example.media-tools",
  "name": "Media Tools",
  "version": "1.0.0",
  "api_version": 2,
  "entrypoint": "./media-tools",
  "permissions": ["core.media.playback.read", "core.media.playback.control"],
  "uses": [{"id": "core.media", "min_version": "1.0.0", "max_version": "2.0.0"}],
  "files": []
}
```

All declared permissions are required. Users approve before execution and can view/revoke them in Plugins. Adding permissions in an update requires approval. Bundled plugins can be removed or disabled and have no elevated permissions.

C++17 plugins implement catalog and invoke, and can override init to obtain the Helper host. See [typed imports](../IMPORTS.md). Reserve stdout for SDK messages and send diagnostics to stderr.

Providers declare `capability_schemas` paths in their source manifest. Packing validates and embeds those schemas into the packaged manifest's `capabilities`, adding schema resources to `files`. Capability IDs and permission IDs start with the provider's plugin ID. Use `airdeck add` to generate typed C++ clients. Register generated dispatch using `host.Provide`, `host.provide`, or the equivalent API; publish declared topic values through `host.Publish`/`publish`.

Consumers declare both `dependencies` (plugin ID, `min_version`, optional exclusive `max_version`) and `uses` (capability ID, `provider`, compatible versions). Dependencies download only from the configured marketplace or bundled archives, with one approval flow for the resolved package set.

See [C++ examples](plugins/examples/README.md) for playback subscriptions and a recording provider. Build and pack:

```sh
cd deck-plugins
./scripts/build_all.sh
# Individual package:
./scripts/pack_deckplugin.sh plugins/myplugin
```

The PC helper offers hotkey and launch packages. OBS is maintained outside this public repository; its implementation is private. Core mouse, keyboard, media and volume functionality is hosted in Go without sidecars. Legacy plugins must adopt API v2 and required permission declarations; see [architecture and migration](../docs/capability-architecture.md).

### Bundling into the PC Helper

The SDK build only writes plugin packages into `dist/`. The app build passes an explicit destination:

```sh
./scripts/build_all.sh --bundle-to /absolute/path/to/air_mouse/pc_app/assets/plugins
```
