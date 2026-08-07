
import pandas as pd 

#Read the csv file
df = pd.read_csv("data//SampleSuperstore.csv")

#Display the first 5 rows
print(df.head())

#Display column names
print("\nColumns:")
print(df.columns())

#Display rows and columns
print("\nShape:")
print(df.shape)

#Diaplay dataset information
print("\nIjnformation")
print(df.info())

