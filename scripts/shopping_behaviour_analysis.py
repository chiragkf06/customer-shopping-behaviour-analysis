import os
from getpass import getpass
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / 'data' / 'customer_shopping_behaviour.csv'
df = pd.read_csv(DATA)

#Prints the first 5 rows to show how the data looks like
print(df.head())

#Dataset information - columns, data types, no. of entries, etc.
print(df.info())

#Statistical summary of the dataset
print(df.describe(include='all'))

#Check for missing/null values in the dataset
print(df.isnull().sum())  

#Fill missing values in 'Review Rating' column with the median values of the respective 'Category'
df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())  

#Convert column names to lowercase and replace spacrs with underscores to maintain data consistency
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')
print(df.columns) 
#Rename the column 'purchase_amount_(usd)' for better readability
df = df.rename(columns={'purchase_amount_(usd)': 'purchase_amount'})
print(df.columns) 

#Create a new column age group for better analysis of patterns and understanding of customer behaviour
labels = ['Young Adult', 'Adult', 'Middle-aged', 'Senior']
df['age_group'] = pd.qcut(df['age'], q=4, labels = labels) #split the age into 4 equal groups and assign labels
print(df[['age', 'age_group']].head(10))

#Create a new column purchase_frequency_days to make it easier to analyze the frequency of purchases made by customers
frequency_mapping = {'Fortnightly': 14,
                     'Weekly': 7,
                     'Monthly': 30,
                     'Quarterly': 90,
                     'Bi-Weekly': 14,
                     'Annually': 365,
                     'Every 3 Months': 90
                    }
df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(df[['frequency_of_purchases', 'purchase_frequency_days']].head(10))

#Removing extra column promo_code_usrd 
print(df['discount_applied'] == df['promo_code_used'])
df = df.drop('promo_code_used', axis=1)
print(df.columns)




# Connecting to mySQL database 

from sqlalchemy import create_engine
from sqlalchemy.engine import URL

username = 'root'
password = os.getenv('MYSQL_PASSWORD') or getpass('MySQL password: ')
host = 'localhost'
port = '3306'
database = 'shopping_behaviour'

url = URL.create('mysql+pymysql', username=username, password=password,
                 host=host, port=int(port), database=database)
engine = create_engine(url)

#Write datadframe to MySQL
table_name = 'customer_behaviour'
df.to_sql(table_name, engine, if_exists='replace', index=False)

pd.read_sql(f'SELECT * FROM customer_behaviour LIMIT 10', engine)