from pathlib import Path
import runpy
import unittest

base = runpy.run_path(str(Path(__file__).resolve().parents[1] / "vi_du_python" / "10_command.py"))

class MacroCommand(base["Command"]):
    def __init__(self, commands):
        self.commands = commands

    def execute(self):
        results = []
        for command in self.commands:
            results.append(command.execute())
        return results

class TestAdvanced(unittest.TestCase):
    def test_extension_and_regression(self):
        light = base["Light"]()
        macro = MacroCommand([base["TurnOnCommand"](light), base["TurnOffCommand"](light)])
        self.assertEqual(base["RemoteControl"](macro).press(), ["Light on", "Light off"])

if __name__ == "__main__":
    unittest.main()
