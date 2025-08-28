import os
import zipfile
from kaggle.api.kaggle_api_extended import KaggleApi

KAGGLE_DATASET = "nicapotato/womens-ecommerce-clothing-reviews"

DOWNLOAD_DIR = "data"

ZIP_PATH = os.path.join(DOWNLOAD_DIR, "womens-ecommerce-clothing-reviews.zip")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)

api = KaggleApi()
api.authenticate()

print(f'Downloading{KAGGLE_DATASET}...')

api.dataset_download_files(KAGGLE_DATASET, path = DOWNLOAD_DIR, unzip = True)

print(f"Dataset downloaded and unzipped to '{DOWNLOAD_DIR}'")