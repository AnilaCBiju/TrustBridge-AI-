
import pandas as pd

# Load dataset
df = pd.read_csv(
    "C:/Users/LENOVO/Desktop/SmartSupportAI/Data/20000-Utterances-Training-dataset-for-chatbots-virtual-assistant-Bitext-sample.csv"
)

# Display first 5 records
print("\nFirst 5 records:")
print(df.head())

# Dataset shape
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
