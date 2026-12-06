
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "Data" / "20000-Utterances-Training-dataset-for-chatbots-virtual-assistant-Bitext-sample.csv"

df = pd.read_csv(DATA_PATH)

# 1. Number of unique categories
print("\nTotal Categories:")
print(df["category"].nunique())

# 2. Category distribution
print("\nCategory Distribution:")
print(df["category"].value_counts())

# 3. Number of unique intents
print("\nTotal Intents:")
print(df["intent"].nunique())

# 4. Intent distribution
print("\nTop 15 Intents:")
print(df["intent"].value_counts().head(15))

# 5. Sample customer questions
print("\nSample Customer Questions:")
for question in df["utterance"].head(10):
    print("-", question)
