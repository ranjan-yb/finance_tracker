# Cleaning and categorizing logic
import pandas as pd



def clean_transaction_data(file_path):
    df = pd.read_csv(file_path)
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    df['category'] = df['category'].str.title().fillna('Uncategorized')
    df['description'] = df['description'].str.strip()
    df['description'] = df['description'].str.title()

    df['amount'] = df['amount'].fillna(0)

    df = df.drop_duplicates()

    print("Cleaned Data Preview:")
    # print(df.head())
    return df

def calculate_total_spending(file_path):
    df = pd.read_csv(file_path)
    total_spending = df['amount'].sum()
    return total_spending
