# Project: IPL Match Data Explorer
# Objective: Load IPL dataset and perform analysis

import pandas as pd
import numpy as np

# Load CSV safely
df = pd.read_csv(
    r"C:\Users\panka\OneDrive\Desktop\Data science\project 3\ipl.csv",
    encoding='latin1',
   
)


print("First 5 Rows:")
print(df.head())

# DATASET INFO
print("\nDataset Information:")
print(df.info())


print("\nStatistical Summary:")
print(df.describe())


print("\nTotal Matches Played Each Season:")
matches_per_season = df['season'].value_counts().sort_index()
print(matches_per_season)

print("\nTeam Wins Count:")
team_wins = df['winner'].value_counts()
print(team_wins)


print("\nTeam With Most Wins:")
print(team_wins.idxmax())


venue_name = "Wankhede Stadium"

venue_matches = df[df['venue'] == venue_name]

print(f"\nMatches Played At {venue_name}:")
print(venue_matches)


print("\nTop 5 Player of Match Winners:")
top_players = df['player_of_match'].value_counts().head(5)
print(top_players)


print("\nMissing Values:")
print(df.isnull().sum())

clean_df = df.dropna()

print("\nDataset Shape Before Dropna:")
print(df.shape)

print("\nDataset Shape After Dropna:")
print(clean_df.shape)

print("\nMissing Values After Dropna:")
print(clean_df.isnull().sum())