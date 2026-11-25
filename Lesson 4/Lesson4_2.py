import pandas as pd

data = pd.read_csv("mymoviedb.csv", engine = "python", on_bad_lines = "skip")

data["Vote_Average"] = pd.to_numeric(data["Vote_Average"], errors = "coerce")

data["Vote_Count"] = pd.to_numeric(data["Vote_Count"], errors = "coerce")

print("First 5 rows of the dataset:")
print(data.head())

print("\nRows 5 to 9 and Coulmns 1 to 3:")
print(data.iloc[5:10, 1:4])

print("\nMovies with Vote Average greater than 8:")
print(data.loc[data["Vote_Average"] > 8, ["Title", "Vote_Average"]])

print("\nNumber of movies for each language:")
print(data["Original_Language"].value_counts())

print("\nAverage rating based on language:")
print(data.groupby("Original_Language")["Vote_Average"].mean())

print("\nAverage Vote Count based on language:")
print(data.groupby("Original_Language")["Vote_Count"].mean())

print("\nAverage Vote Count based on language and genre:")
print(data.groupby(["Original_Language", "Genre"])["Vote_Average"].mean())

print("\nMovie Statistics:")
print(
    data.agg(
        {
            "Popularity": ["min", "max", "mean", "median"],
            "Vote_Average": ["min", "max", "mean", "median"],
            "Vote_Count": ["min", "max", "mean", "median"],
        }
    )
)

print("\nMovies sorted by vote average")
data_sorted = data.sort_values(by = "Vote_Average", ascending = False)
print(data_sorted[["Title", "Vote_Average"]].head(10))

print("\nMost Popular Movies:")
popular_movies = data.sort_values(by = "Popularity", ascending = False)
print(popular_movies[["Title", "Popularity"]].head(10))

data["PopularityPlus10"] = data["Popularity"] + 10

print("\nPopularity+ 10:")
print(data[["Title", "Popularity", "PopularityPlus10"]].head())

data["MovieScore"] = data["Vote_Average"] * data["Popularity"]

print("\nMovie Score:")
print(data[["Title", "Vote_Average", "Popularity", "MovieScore"]].head())

data["VoteScore"]= data["Vote_Average"] * data["Vote_Count"]
print("\nVote Score: ")
print(data[["Title", "Vote_Average", "Vote_Count", "VoteScore"]].head())

data["TitleLowercase"] = data["Title"].str.lower()

print("\nMovie Titles in Lowercase:")
print(data[["Title", "TitleLowercase"]].head())

data["TitleUppercase"] = data["Title"].str.upper()

print("\nMovies Titles in UpperCase:")
print(data[["Title", "TitleUppercase"]].head())

data["TitleLength"] = data["Title"].str.len()

print("\nMovie Title Length:")
print(data[["Title", "TitleLength"]].head())

data["FirstGenre"] = data["Genre"].str.split(",").str.get(0)

print("\nFirst Genre:")
print(data[["Title", "Genre", "FirstGenre"]].head())

print("\nNumber of Movies in each First Genre: ")
print(data['FirstGenre'].value_counts())

data["LanguageName"] = data["Original_Language"].replace(
    {"en": "English", "fr": "French", "es": "Spanish", "ja": "Japanese", "hi": "Hindi"}
)

print("\nLanguage Names") 
print(data[["Original_Language", "LanguageName"]].head(20))

data = data.rename(
    columns = {"Vote_Count": "Total_Votes", "Vote_Average": "Average_Rating"}
)

print("\nColumn Names After Remaining:")
print(data.columns)

data_sorted = data.sort_values(
    by = ["Original_Language","Average_Rating"], ascending = [True, False]
)

print("\nSorted by Langauge and Rating:")
print(data_sorted[["Title", "Original_Language", "Average_Rating"]].head(20))

data.to_csv("changedMovieData.csv", index = False)

print("\nModified movie data saved successfully!")