# src/utils/cache_manager.py

import json
import hashlib
from pathlib import Path


class CacheManager:

    CACHE_FILE = "cache/processed_files.json"

    @classmethod
    def load_cache(cls):

        cache_path = Path(
            cls.CACHE_FILE
        )

        if not cache_path.exists():
            return {}

        with open(
            cache_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    @classmethod
    def save_cache(
        cls,
        cache
    ):

        cache_path = Path(
            cls.CACHE_FILE
        )

        cache_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            cache_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                cache,
                file,
                indent=4
            )

    @staticmethod
    def calculate_hash(
        file_path
    ):

        sha256 = hashlib.sha256()

        with open(
            file_path,
            "rb"
        ) as file:

            while chunk := file.read(8192):
                sha256.update(chunk)

        return sha256.hexdigest()