# Dataset folder

The MovieLens dataset is intentionally not stored in this Git repository. From the repository root, run:

```bash
python scripts/download_dataset.py
```

The script downloads and extracts `ratings.csv` and `movies.csv` into `data/ml-latest-small/`.
