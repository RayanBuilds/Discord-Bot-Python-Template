#!/usr/bin/env python3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.config import ConfigLoader, ConfigError


def main() -> None:
    print("Validating configuration files...")
    loader = ConfigLoader()
    try:
        loader.validate_all()
        print("  ✅ All config files exist and are valid.")
    except ConfigError as e:
        print(f"  ❌ {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
