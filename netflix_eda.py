import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

# Display first 5 rows
print(df.head())

# Dataset information
print("\nDataset Info:")
print(df.info())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# ---------------- CONTENT TYPE COUNT ----------------
plt.figure(figsize=(6,5))

sns.countplot(x='type', data=df)

plt.title("Movies vs TV Shows")

plt.savefig("images/content_type.png")
plt.close()

# ---------------- TOP 10 COUNTRIES ----------------
top_countries = df['country'].value_counts().head(10)

plt.figure(figsize=(10,5))

top_countries.plot(kind='bar')

plt.title("Top 10 Countries with Netflix Content")
plt.xlabel("Country")
plt.ylabel("Count")

plt.savefig("images/top_countries.png")
plt.close()

# ---------------- RELEASE YEAR DISTRIBUTION ----------------
plt.figure(figsize=(10,5))

df['release_year'].hist(bins=20)

plt.title("Distribution of Release Years")
plt.xlabel("Release Year")
plt.ylabel("Count")

plt.savefig("images/release_year.png")
plt.close()

print("Netflix EDA completed successfully!")