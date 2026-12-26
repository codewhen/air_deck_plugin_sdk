#!/usr/bin/env python3
"""Build standalone API v2 tutorial packages using installed, local toolchains."""
import argparse
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]

def run(args, **kwargs):
    subprocess.run(list(map(str, args)), check=True, **kwargs)

def build(language, output, plugin_dir=None, binary_name="echo-plugin"):
    if language != 'cpp':
        raise ValueError('Only C++ plugins are supported')
    if not re.fullmatch(r"[A-Za-z0-9_-]+", binary_name): raise ValueError("Invalid binary name")
    sdk = ROOT / 'deck-plugins'
    source = plugin_dir.resolve() if plugin_dir else sdk / 'plugins/examples' / language
    with tempfile.TemporaryDirectory(prefix='airdeck-example-') as tmp:
        stage = Path(tmp)
        manifest = json.loads((source / 'manifest.json').read_text())
        windows = sys.platform == 'win32'
        binary = binary_name + ('.exe' if windows else '')
        run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O2', '-I', sdk/'sdk/cpp', '-I', sdk/'sdk/cpp/vendor', source/'main.cpp', '-o', stage/binary])
        manifest['entrypoint'] = './' + binary
        shutil.copy2(ROOT/'LICENSE', stage/'LICENSE.sdk')
        shutil.copy2(ROOT/'THIRD_PARTY_NOTICES.md', stage/'THIRD_PARTY_NOTICES.md')
        shutil.copy2(sdk/'sdk/cpp/vendor/LICENSE.MIT', stage/'LICENSE.nlohmann-json')
        # Runtime files, excluding original implementation/build sources.
        manifest['files'] = [p.relative_to(stage).as_posix() for p in sorted(stage.rglob('*')) if p.is_file() and p.name not in (binary, 'manifest.json')]
        (stage/'manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
        run([sys.executable, ROOT/'capabilities/tools/pack_plugin.py', stage, output/language])
    return output/language/(manifest['id']+'.deckPlugin')

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('language', choices=['cpp','all'])
    parser.add_argument('--out', type=Path, default=ROOT/'deck-plugins/dist/examples')
    parser.add_argument('--plugin-dir', type=Path, help='Custom template directory inside deck-plugins (one language only)')
    args = parser.parse_args()
    if args.language == 'all' and args.plugin_dir: parser.error('--plugin-dir needs one language')
    build('cpp', args.out.resolve(), args.plugin_dir)

if __name__ == '__main__': main()
