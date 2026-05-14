import pandas as pd 
import numpy as np
from pathlib import Path

#Load Data
def load_data(file_path):
    df = pd.read_csv(file_path, encoding='ISO-8859-1')
    print(f"Dataset Loaded Successfully")
    print(f"Initial Shape: {df.shape}")
    return df

#Data Summary
def data_summary(df):
    print("\nDATA SUMMARY")
    print("-" * 40)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())

#Remove Nulls
def remove_nulls(df):
    before = df.shape[0]
    df = df.dropna(subset=['Customer ID'])
    after = df.shape[0]
    print(f"\nRemove Null Customer IDs: {before - after}")

    return df

#Remove Duplicates
def remove_duplicates(df):
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]
    print(f"Removed Duplicate Rows: {before - after}")

    return df

#Remove the cancelled orders 
def remove_cancelled_orders(df):
    before = df.shape[0]
    df = df[~df['Invoice'].astype(str).str.startswith('C')]
    after = df.shape[0]
    print(f"Remove Cancelled Orders: {before - after}")

    return df

#Remove the invalid values
def remove_invalid_values(df):
    before = df.shape[0]
    df = df[(df['Quantity'] > 0) & (df['Price'] > 0)]
    after = df.shape[0]
    print(f"Removed Invalid Quantity/Price Rows: {before - after}")

    return df 

#Create Total Price
def create_total_price(df):
    df['TotalPrice'] = df['Quantity'] * df['Price']
    print("Created TotalPrice Featur")
    
    return df

#Handel Outlier (iqr)
def handel_outlier(df):
    before = df.shape[0]
    Q1 = df['TotalPrice'].quantile(0.25)
    Q3 = df['TotalPrice'].quantile(0.75)

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    df = df[(df['TotalPrice'] >= lower_bound) & (df['TotalPrice'] <= upper_bound)]

    after = df.shape[0]
    print(f"Removed Outliers: {before - after}")

    return df

#saved clean data
def saved_cleaned_data(df,output_path):
    df.to_csv(output_path, index=False)

    print(f"\nCleaned Dataset Saved To:")
    print(output_path)

#Generate Report 
def generate_report(df, report_path):
    with open(report_path, 'w') as file:
        file.write("DATA CLEANING REPORT\n")
        file.write("=" * 40 + "\n\n")

        file.write(f"Final Dataset Shape: {df.shape}\n\n")

        file.write("Columns:\n")
        for col in df.columns:
            file.write(f"- {col}\n")

    print(f"Cleaning Report Saved To:")
    print(report_path)

#Main Pipeline
def main():

    BASE_DIR = Path(__file__).resolve().parents[2]

    raw_data_path = BASE_DIR / "dataset/raw/online_retail_II.csv"
    cleaned_data_path = BASE_DIR / "dataset/processed/cleaned_data.csv"
    report_path = BASE_DIR / "outputs/reports/data_cleaning_report.txt"
    
    #Create directories if missing
    Path(BASE_DIR / "dataset/processed").mkdir(parents=True, exist_ok=True)
    Path(BASE_DIR / "outputs/reports").mkdir(parents=True, exist_ok=True)
    
    #Load
    df = load_data(raw_data_path)

    #Summary
    data_summary(df)

    #Cleaning Steps
    df = remove_nulls(df)
    df = remove_duplicates(df)
    df = remove_cancelled_orders(df)
    df = remove_invalid_values(df)
    df = create_total_price(df)
    df = handel_outlier(df)

    #Save outputs
    saved_cleaned_data(df, cleaned_data_path)
    generate_report(df, report_path)
    print("\nDATA CLEANING PIPELINE COMPLETED")

    print(f"\nFinal Dataset Shape: {df.shape}")

    cleaned_percentage = (df.shape[0] / 1067371) * 100
    print(f"Data Retained: {cleaned_percentage:.2f}%")

if __name__ == "__main__":
    main()

