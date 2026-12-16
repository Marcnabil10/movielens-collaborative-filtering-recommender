# MovieLens Collaborative Filtering Recommender

A Python project that builds and evaluates a movie-rating recommendation approach using **user-based** and **item-based collaborative filtering** on the MovieLens dataset.

The notebook compares similarity measures, predicts missing ratings from the nearest neighbours, evaluates prediction quality, and explores mean-centred user-based prediction.

## Project highlights

- Explores the MovieLens ratings data and the sparsity of the user–item matrix.
- Implements Euclidean, cosine, and Pearson similarity.
- Finds the top-*k* nearest users or movies.
- Predicts ratings with similarity-weighted collaborative filtering.
- Compares user-based and item-based approaches for several *k* values.
- Evaluates predictions using **MAE** and **RMSE**, while also tracking the fraction of test ratings that could not be predicted.
- Tests a mean-centred Pearson prediction variant.

## Dataset

This project uses **MovieLens Latest Small (`ml-latest-small`)** from GroupLens Research. The dataset is not committed to this repository; download it locally using the script below. GroupLens asks users to review the dataset's README and terms of use, and notes that the latest datasets may change over time.

Official source: https://grouplens.org/datasets/movielens/latest/

The notebook's saved analysis was run on a snapshot containing:

- 100,836 ratings
- 610 users
- 9,724 movies with at least one rating
- 9,742 movie metadata records
- Approximately 98.3% sparsity in the user–item matrix

Please do not redistribute the dataset files in this repository. Download them directly from GroupLens and follow the terms included with the dataset.

## Repository structure

```text
movielens-collaborative-filtering-recommender/
├── data/
│   └── README.md
├── notebooks/
│   └── movie_recommendation_system.ipynb
├── scripts/
│   └── download_dataset.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Marcnabil10/movielens-collaborative-filtering-recommender.git
cd movielens-collaborative-filtering-recommender
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the dataset

```bash
python scripts/download_dataset.py
```

The script downloads the official MovieLens Latest Small archive and extracts `ratings.csv` and `movies.csv` into `data/ml-latest-small/`.

### 5. Run the notebook

Run Jupyter from the repository root so the relative data path resolves correctly:

```bash
jupyter notebook notebooks/movie_recommendation_system.ipynb
```

Run the cells from top to bottom.

## Evaluation snapshot

The following table summarizes representative results from the notebook experiment run:

| Experiment | MAE | RMSE | Test ratings without a prediction |
|---|---:|---:|---:|
| Item-based, Euclidean, k = 50 | 0.7852 | 1.0453 | 38.59% |
| User-based, Euclidean, k = 50 | 0.8313 | 1.1182 | 59.97% |
| User-based, plain Pearson, k = 20 | — | 1.2329 | — |
| User-based, mean-centred Pearson, k = 20 | — | 1.1589 | — |

These are results from the saved notebook run, not a guarantee that every future run will produce identical results. The GroupLens latest dataset can change over time.

## Limitations and possible improvements

- The user–item matrix is highly sparse, so some test ratings have no available neighbour-based prediction.
- The current prediction methods are simple similarity-weighted baselines.
- New users and movies with little rating history create cold-start cases.
- Further work could add a fallback predictor, bias terms, top-*N* recommendation lists, and a content-based or hybrid approach.

## Technologies

- Python
- pandas
- NumPy
- Matplotlib
- Jupyter Notebook

## Citation

If you use the MovieLens dataset in academic work, refer to the dataset's README and cite:

Harper, F. M., & Konstan, J. A. (2015). *The MovieLens Datasets: History and Context*. ACM Transactions on Interactive Intelligent Systems, 5(4). https://doi.org/10.1145/2827872
