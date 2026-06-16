import pandas as pd
import os

print("Current Directory:", os.getcwd())

df = pd.read_csv('data/raw/online_retail.csv')

print("Original Shape:", df.shape)

print(df.head())

#Remove Missing Customer IDs
df = df.dropna(subset=['CustomerID'])

#Check
print("After CustomerID Cleaning:", df.shape)

#Remove Negative Quantities
df = df[df['Quantity'] > 0]

#check
print("After Quantity Cleaning:", df.shape)

#Remove Invalid Prices
df = df[df['UnitPrice'] > 0]

#Check
print("After Unitprice Cleaning:", df.shape)

#Remove Duplicates
df = df.drop_duplicates()

#check
print("After Removing Duplicates:", df.shape)

#Create Revenue Column
df['Revenue'] = df['Quantity'] * df['UnitPrice']

#check
df[['Quantity','UnitPrice','Revenue']].head()

#Convert Date Column
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

#Extract
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Day'] = df['InvoiceDate'].dt.day

#Verify Clean Dataset
print(df.isnull().sum())

print(df.duplicated().sum())

# Save cleaned dataset

df.to_csv(
    'data/cleaned/retail_cleaned.csv',
    index=False
)

print("Cleaned dataset saved successfully!")


# Save cleaned dataset

df.to_csv(
    'data/cleaned/retail_cleaned.csv',
    index=False
)

print("Cleaned dataset saved successfully!")

# Verify saved dataset

test = pd.read_csv('data/cleaned/retail_cleaned.csv')

print("Saved Dataset Shape:", test.shape)