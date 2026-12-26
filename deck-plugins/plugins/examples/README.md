# C++ plugin examples

From the SDK root, build and test Echo Beep outside the checkout.

```sh
python3 tools/build_examples.py cpp
python3 tools/test_packaged_examples.py deck-plugins/dist/examples/cpp/*.deckPlugin
```

The playback consumer and recording descriptor demonstrate typed imports and explicit exports. Run `bash tools/test_cpp_imports.sh` for both. See [the C++ guide](../../../IMPORTS.md).
