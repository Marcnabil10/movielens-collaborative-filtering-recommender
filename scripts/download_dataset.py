"""Download the MovieLens Latest Small dataset from GroupLens Research."""

from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

DATASET_URL = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
ZIP_PATH = DATA_DIR / "ml-latest-small.zip"
EXTRACTED_DIR = DATA_DIR / "ml-latest-small"
REQUIRED_FILES = ("ml-latest-small/ratings.csv", "ml-latest-small/movies.csv")


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if all((EXTRACTED_DIR / name.split("/")[-1]).is_file() for name in REQUIRED_FILES):
        print(f"MovieLens data already exists at: {EXTRACTED_DIR}")
        return

    print("Downloading MovieLens Latest Small from GroupLens...")
    with urlopen(DATASET_URL, timeout=60) as response:
        ZIP_PATH.write_bytes(response.read())

    print("Extracting ratings.csv and movies.csv...")
    with ZipFile(ZIP_PATH) as archive:
        available = set(archive.namelist())
        missing = [name for name in REQUIRED_FILES if name not in available]
        if missing:
            raise RuntimeError(f"The downloaded archive is missing expected files: {missing}")

        EXTRACTED_DIR.mkdir(parents=True, exist_ok=True)
        for member in REQUIRED_FILES:
            destination = EXTRACTED_DIR / member.split("/")[-1]
            with archive.open(member) as source, destination.open("wb") as target:
                target.write(source.read())

    ZIP_PATH.unlink(missing_ok=True)
    print(f"Dataset ready at: {EXTRACTED_DIR}")
    print("Please review the GroupLens README and dataset terms before using the data.")


if __name__ == "__main__":
    main()
