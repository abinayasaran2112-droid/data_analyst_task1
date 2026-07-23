import pandas as pd

df = pd.read_csv("netflix_titles.csv")

summary = []
summary.append("Initial shape: {}".format(df.shape))

df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
summary.append("Standardized column names to lowercase with underscores")

null_counts_before = df.isnull().sum()
summary.append("Missing values before cleaning:\n{}".format(null_counts_before.to_string()))

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")
df["country"] = df["country"].fillna("Unknown")
df["rating"] = df["rating"].fillna(df["rating"].mode()[0])

df = df.dropna(subset=["date_added"])
summary.append("Dropped rows with missing date_added")

duplicates_found = df.duplicated().sum()
df = df.drop_duplicates()
summary.append("Duplicate rows found and removed: {}".format(duplicates_found))

df["type"] = df["type"].str.strip().str.title()
df["country"] = df["country"].str.strip()
df["rating"] = df["rating"].str.strip()

df["date_added"] = pd.to_datetime(df["date_added"].str.strip(), errors="coerce")
df["date_added"] = df["date_added"].dt.strftime("%d-%m-%Y")

df["release_year"] = df["release_year"].astype(int)

null_counts_after = df.isnull().sum()
summary.append("Missing values after cleaning:\n{}".format(null_counts_after.to_string()))
summary.append("Final shape: {}".format(df.shape))

df.to_csv("netflix_titles_cleaned.csv", index=False)

with open("cleaning_summary.txt", "w") as f:
    f.write("\n\n".join(summary))

print("\n\n".join(summary))
