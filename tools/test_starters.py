#!/usr/bin/env python3
"""Build the C++ starter, then test isolated packages and identities."""
import json
from pathlib import Path
import tempfile
import unittest
from plugin import ROOT, create
from build_examples import build
from test_packaged_examples import exercise

class Starters(unittest.TestCase):
    def test_rejects_invalid_identity_and_existing_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = Path(tmp)/'hello'
            with self.assertRaises(ValueError): create('cpp',destination,'../bad','Hello')
            self.assertFalse(destination.exists())
            create('cpp',destination,'com.example.hello','Hello')
            before=(destination/'main.cpp').read_bytes()
            with self.assertRaises(ValueError): create('cpp',destination,'com.example.hello','New name')
            self.assertEqual(before,(destination/'main.cpp').read_bytes())

    def test_all_starters_build_and_run_without_the_checkout(self):
        with tempfile.TemporaryDirectory(prefix='_starter-tests-',dir=ROOT/'deck-plugins/plugins') as tmp, tempfile.TemporaryDirectory() as out:
            directory = Path(tmp)/'cpp'
            create('cpp',directory,'com.example.hello_cpp','Hello AirDeck')
            package = build('cpp',Path(out),directory,'plugin')
            exercise(package,'hello')
            self.assertEqual(json.loads((directory/'manifest.json').read_text())['permissions'], [])

if __name__=='__main__': unittest.main()
