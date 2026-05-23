import pandas as pd
import math

# Part 1 — Loading & Inspection

# Load dataset
df = pd.read_csv('train.csv')

# Show shape (rows, columns)
data_shape = df.shape
print(data_shape)

# Show column names
column_names = df.columns
print(column_names)

# Show data types
data_types = df.dtypes
print(data_types)

# Show missing values per column
missing_val_col = df.isnull().sum()
print(missing_val_col)

# All in one method
data_info = df.info()
print(data_info)

#Part 2 — Cleaning

#Fill missing ages
age = df['Age']

age_filled = round(age.fillna(df.groupby('Sex')['Age'].transform('median')), 0).astype(int)
print(age_filled)

# Remove duplicates
df.drop_duplicates(subset=['Name'], inplace=True)

# Convert categorical columns if needed

df['Sex'] = df['Sex'].astype('category')

# Part 3 — Analysis