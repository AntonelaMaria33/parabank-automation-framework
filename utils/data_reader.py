import json
from pathlib import Path


def load_test_data(file_name):
    file_path = Path("fixtures") / file_name

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)