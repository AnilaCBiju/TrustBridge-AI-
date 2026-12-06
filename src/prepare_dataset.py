
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load dataset
DATA_PATH = BASE_DIR / "Data" / "20000-Utterances-Training-dataset-for-chatbots-virtual-assistant-Bitext-sample.csv"

df = pd.read_csv(DATA_PATH)

print("Original dataset:", df.shape)

# Remove duplicate records
df = df.drop_duplicates()

# Remove unnecessary spaces
df["utterance"] = df["utterance"].str.strip()

# Remove empty utterances
df = df[df["utterance"].notna() & (df["utterance"] != "")]

print("After cleaning:", df.shape)

# Check unique intents
print("\nTotal intents:", df["intent"].nunique())

# Split dataset into training and testing
train_df, test_df = train_test_split(
    df,
    test_size=0.20,
    random_state=42,
    stratify=df["intent"]
)

# Create output directory
OUTPUT_DIR = BASE_DIR / "Data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Save datasets
train_df.to_csv(OUTPUT_DIR / "train.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test.csv", index=False)

print("\nTraining dataset:", train_df.shape)
print("Testing dataset:", test_df.shape)

print("\nDataset preparation completed!")
