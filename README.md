# AirDeck Plugin SDK

Open-source SDK, capability contracts and examples for community AirDeck plugins.

- [Plugin authoring and protocol](deck-plugins/README.md)
- [Examples](deck-plugins/plugins/examples/README.md)
- [Capability architecture](docs/capability-architecture.md)
- [Capability generator](capabilities/README.md)

## Start with one working button

AirDeck plugins use C++17 and run on the desktop Helper. Pair Android to add the button to a deck. The isolated test works before installation.

```sh
python3 tools/plugin.py create cpp my-first-plugin --id com.yourname.hello --name "Hello AirDeck"
python3 tools/plugin.py build my-first-plugin
python3 tools/plugin.py test my-first-plugin
```

- [Build and install the first button](docs/plugin-development/get-started/index.mdx)
- [Read media playback and subscribe to changes](docs/plugin-development/guides/playback.mdx)
- [Import recording status from OBS](docs/plugin-development/guides/obs.mdx)
- [Publish a typed listener](docs/plugin-development/guides/export.mdx)
- [Migrate an existing plugin](docs/plugin-development/guides/migration.mdx)
- [Browse the API reference](docs/plugin-development/reference/index.mdx)

## Build and test

Use C++17, CMake, and Python 3.11+ for the authoring tools. Reproducing the Helper contracts also requires gofmt.

```sh
bash deck-plugins/scripts/build_all.sh
bash tools/test_cpp_imports.sh
```

Packages are written to `deck-plugins/dist/`. Install `.deckPlugin` packages using the released PC Helper's Plugins interface. The Android and PC Helper sources are not required to author plugins.

Run the C++ IPC and contract generation checks with the following command.

```sh
python3 -m unittest discover -s capabilities/tests -v
```

Regenerate SDK contracts with `python3 capabilities/tools/generate.py`. Private host asset generation is opt-in through `--host-root /path/to/app`.

## License

Project code is licensed under Apache-2.0. Vendored third-party files retain their own licenses; see THIRD_PARTY_NOTICES.md.

## Community plugin development

This public repository provides SDK source, capability contracts, examples and packaging tools for creating independent community plugins. Developers may build and include the SDK in their own plugin executables under its license. Their plugins may be open source or closed source, free or paid. AirDeck-owned private plugin implementations are maintained outside this repository and may be distributed as binary packages. The SDK is a library/toolkit; it does not require bundling a separate SDK executable.

## Developer documentation

The website at https://www.codewhen.com/airdeck/docs renders the public guide in [docs/plugin-development](docs/plugin-development/index.mdx). Submit documentation contributions here. The website adopts reviewed SDK commits; updates are not deployed automatically from this repository.

```sh
python3 tools/check_docs.py
python3 tools/build_examples.py cpp
python3 tools/test_packaged_examples.py deck-plugins/dist/examples/*/*.deckPlugin
```

## Capability imports

Use [typed imports](IMPORTS.md) to add a built-in or community capability to an existing manifest. The [migration checklist](docs/plugin-development/guides/migration.mdx) covers saved actions and listeners for authors moving to C++.

Core reference tables are generated from schemas with `python3 tools/generate_reference_docs.py`. Validate all pages with `python3 tools/check_docs.py`. Run the C++ scaffold/build/package tests with `python3 tools/test_starters.py`.
