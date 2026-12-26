# Typed C++ capability imports

From a project containing `manifest.json`, run `airdeck add core.media`, choose playback read and mark it required. Keep the generated `include/` directory, `airdeck.lock` and manifest together. Add `include` to your compiler search path.

| Task | Guide |
| --- | --- |
| Build a complete read and subscription example | [Playback](docs/plugin-development/guides/playback.mdx) |
| Import a Marketplace provider with optional access | [OBS recording and audio](docs/plugin-development/guides/obs.mdx) |
| Generate a contract from public C++ fields | [Export a listener](docs/plugin-development/guides/export.mdx) |
| Bind state to a phone control | [Deck listeners](docs/plugin-development/deck-listeners.mdx) |
| Maintain existing actions | [C++ migration](docs/plugin-development/guides/migration.mdx) |

Run `bash tools/test_cpp_imports.sh` from the SDK root to compile the local recording descriptor, import its schema, and test playback through a simulated Helper.
