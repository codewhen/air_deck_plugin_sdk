#!/usr/bin/env bash
set -euo pipefail
sdk="$(cd "$(dirname "$0")/.." && pwd)"
project="$(mktemp -d)"
trap 'rm -rf "$project"' EXIT
cp "$sdk/deck-plugins/plugins/examples/playback/"{manifest.json,main.cpp,CMakeLists.txt} "$project/"
cd "$project"
"$sdk/airdeck" add core.media --permission core.media.playback.read --no-optional
cpp="$sdk/deck-plugins/sdk/cpp"
"${CXX:-c++}" -std=c++17 -I"$cpp" -I"$cpp/vendor" "$sdk/deck-plugins/plugins/examples/recording/descriptor.cpp" -o descriptor
./descriptor > state.json
if grep -q lastError state.json; then exit 1; fi
"$sdk/airdeck" add com.example.recorder.state --local state.json --optional --permission com.example.recorder.state.recording.read
echo '#include <airdeck/com_example_recorder_state.hpp>' > consumer.cpp
echo 'bool active(airdeck::com_example_recorder_state::Recording state) { return state.active; }' >> consumer.cpp
"${CXX:-c++}" -std=c++17 -Iinclude -fsyntax-only consumer.cpp
cmake -S . -B build
cmake --build build
python3 "$sdk/tools/check_playback.py"
