"""Exercise native plugin argument precedence with a simulated Helper."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1] / "deck-plugins/plugins"


class Builtins(unittest.TestCase):
    def check_action(self, plugin, method, field, body, payload, action, expected):
        executable = ROOT / plugin / (plugin + "-plugin" + (".exe" if sys.platform == "win32" else ""))
        invoke = dict(op="invoke", action=action, body=body, payload=payload)
        result = dict(op="capability.result", value={})
        # Send the reply only after receiving the request on the IPC channel.
        with subprocess.Popen([executable], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:
            try:
                print(json.dumps(invoke), file=proc.stdin, flush=True)
                call = json.loads(proc.stdout.readline())
                self.assertEqual(call["action"], method)
                self.assertEqual(call["payload"], {field: expected})
                result["ipc_id"] = call["ipc_id"]
                print(json.dumps(result), file=proc.stdin, flush=True)
                self.assertEqual(json.loads(proc.stdout.readline())["op"], "ok")
            finally:
                proc.stdin.close()
                proc.wait(timeout=6)
            self.assertEqual(proc.returncode, 0)

    def test_saved_actions(self):
        for plugin, method, key, value in [
            ("hotkey", "hotkey", "combo", "Ctrl+A"),
            ("launch", "launch", "path", "/body"),
        ]:
            field = "combo" if plugin == "hotkey" else "target"
            for body, payload, expected in [
                ({key: value}, {key: "other"}, value),
                ({}, {key: value}, value),
                ({"target": value}, {}, value),
                ({}, {"target": value}, value),
                ({}, {}, "fallback"),
                ("invalid", {key: value}, value),
            ]:
                with self.subTest(plugin=plugin, body=body, payload=payload):
                    self.check_action(plugin, method, field, body, payload, "fallback", expected)
            self.check_action(plugin, method, field, {}, {}, "", "")
        self.check_action("launch", "launch", "target", {"app":"body-app"}, {}, "", "body-app")
        self.check_action("launch", "launch", "target", {}, {"app":"payload-app"}, "", "payload-app")


if __name__ == "__main__":
    unittest.main()
