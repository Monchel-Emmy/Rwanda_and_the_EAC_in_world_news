"""Reusable GDELT master-list collection and verification helpers."""

from __future__ import annotations

import csv
import hashlib
import time
import zipfile
from pathlib import Path

import requests

MASTER_URL = "https://data.gdeltproject.org/gdeltv2/masterfilelist.txt"


def download_master_list(output_file: Path, timeout: int = 60) -> str:
    response = requests.get(MASTER_URL, timeout=timeout)

    response.raise_for_status()
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(response.text, encoding="utf-8")
    return response.text


def select_event_files(master_file: Path, date: str) -> list[dict]:
    selected = []
    for line in master_file.read_text(encoding="utf-8").splitlines():
        parts = line.strip().split()
        if len(parts) != 3:
            continue
        size_text, checksum, url = parts
        filename = url.rsplit("/", 1)[-1]
        if filename.startswith(date) and filename.endswith(".export.CSV.zip"):
            selected.append({"filename": filename, "url": url,
                             "size": int(size_text), "checksum": checksum})
    return sorted(selected, key=lambda item: item["filename"])


def download_and_verify(items: list[dict], bronze_dir: Path,
                        pause_seconds: float = 1.0) -> list[dict]:
    bronze_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for item in items:
        filepath = bronze_dir / item["filename"]
        temp_path = bronze_dir / f'{item["filename"]}.part'
        verified = False
        actual_size = None
        actual_checksum = None

        for attempt in range(1, 4):
            try:
                md5 = hashlib.md5()
                actual_size = 0
                with requests.get(item["url"], stream=True, timeout=(30, 120)) as response:
                    response.raise_for_status()
                    with temp_path.open("wb") as output:
                        for chunk in response.iter_content(1024 * 1024):
                            if chunk:
                                md5.update(chunk)
                                actual_size += len(chunk)
                                output.write(chunk)

                actual_checksum = md5.hexdigest()
                size_ok = actual_size == item["size"]
                checksum_ok = actual_checksum.lower() == item["checksum"].lower()
                with zipfile.ZipFile(temp_path, "r") as archive:
                    zip_ok = archive.testzip() is None
                verified = size_ok and checksum_ok and zip_ok
                if not verified:
                    raise ValueError("Size, checksum, or ZIP verification failed")
                temp_path.replace(filepath)
                break
            except Exception:
                temp_path.unlink(missing_ok=True)
                if attempt < 3:
                    time.sleep(5)

        results.append({**item, "actual_size": actual_size,
                         "actual_checksum": actual_checksum, "verified": verified})
        time.sleep(pause_seconds)
    return results


def write_download_log(results: list[dict], log_file: Path) -> None:
    log_file.parent.mkdir(parents=True, exist_ok=True)
    fields = ["filename", "url", "size", "checksum", "actual_size",
              "actual_checksum", "verified"]
    with log_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
