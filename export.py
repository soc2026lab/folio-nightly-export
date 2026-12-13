import sys
from datetime import date, timedelta

import yaml


def load_config(path="config/production.yaml"):
    with open(path) as handle:
        return yaml.safe_load(handle)


def main():
    config = load_config()
    day = sys.argv[1] if len(sys.argv) > 1 else (date.today() - timedelta(days=1)).isoformat()
    source = config["source"]
    target = config["target"]
    print(f"exporting folios for {day} from {source['host']}:{source['port']} to {target['host']}{target['path']}")


if __name__ == "__main__":
    main()
