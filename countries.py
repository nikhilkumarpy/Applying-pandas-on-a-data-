import numpy as np
import pandas as pd

df = pd.read_csv(r"E:\sem 3rd\countries.csv")
# print(df)


# getting the name of the country with the highest population
# print(df[df["population"] == df["population"].max()][["country", "population"]])


# getting the name of the cpountry with the lowest population
print(df[df["population"] == df["population"].min()][["country", "population"]])

# country with the highest democratic score

# for this Im writing a function we can also do this using sorting


def highest_score(df):
    highest = 0
    data = ""
    for index, row in df.iterrows():
        if row["democracy_score"] > highest:
            highest = row["democracy_score"]
            data = row["country"]

    return highest, data


print(highest_score(df))

print()  # just to move to next line

# how many total regions are their

print("total unique regions are", df["region"].nunique())

print()
# how many countries lie in eastern europe
print()
print(
    "There are total",
    df["region"].value_counts()["Eastern Europe"],
    "countries in Eastern Europe",
)
print(df[df["region"] == "Eastern Europe"]["country"])


# who is the political leader of the second highest populated country

print(df[df["population"] == df["population"].nlargest(2).iloc[1]]["political_leader"])

print()
# how many political leaader are their whoes values are unknown

print(df[df["political_leader"].isna()]["country"])

# counting how many countries are their with no leader

print(df[df["political_leader"].isna()]["country"].count())

print()
# how many countries have republic in their name?


def find_republic(country_long):
    count = 0
    for i in country_long:
        if "Republic" in i:
            count += 1
    return count


print(find_republic(df["country_long"]))

print()

# which country in the african region as the highest population

print(df[df["continent"] == "Africa"][["population", "country"]].max())
