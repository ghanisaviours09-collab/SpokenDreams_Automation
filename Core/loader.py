import json
from pathlib import Path


class Loader:
    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.config_path = self.root / "Config"
        self.configs = {}

    def load(self):
        print("[Loader] Loading configuration...")

        for file in self.config_path.glob("*.json"):
            try:
                with open(file, "r", encoding="utf-8") as f:
                    self.configs[file.stem] = json.load(f)
                print(f"  ✓ {file.name}")
            except Exception:
                self.configs[file.stem] = {}
                print(f"  • {file.name} (empty/default)")

        print("[Loader] Done.")