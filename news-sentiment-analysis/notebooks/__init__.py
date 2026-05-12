import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/raw/news_data.csv')

# Descriptive stats
print(df.describe())
print(df['headline'].str.len().describe())  # headline lengths

# Most active publishers
df['publisher'].value_counts().head(10).plot(kind='bar')

# Articles over time
df['date'] = pd.to_datetime(df['date'])
df.groupby(df['date'].dt.date).size().plot()  # publication frequency

# Top keywords (simple version)
from sklearn.feature_extraction.text import CountVectorizer
vec = CountVectorizer(stop_words='english', max_features=20)
vec.fit(df['headline'])
print(vec.get_feature_names_out())