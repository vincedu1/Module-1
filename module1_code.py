import pandas as pd
import matplotlib.pyplot as plt

# Load the two CSV files
market_size_df = pd.read_csv("2022 NBA Team Market Size.csv")
team_stats_df = pd.read_csv("nba_team_stats_00_to_23.csv")

# Use the latest season in stats dataset
latest_season = team_stats_df["season"].max()
latest_stats = team_stats_df[team_stats_df["season"] == latest_season]

# Merge directly on Team abbreviation
merged_df = latest_stats.merge(market_size_df, on="Team", how="inner")

# --- Scatter plot: win percentage vs revenue ---
plt.figure(figsize=(10,6))
plt.scatter(merged_df["Team Revenue (millions)"], merged_df["win_percentage"], s=100, alpha=0.7)

# Add labels
for _, row in merged_df.iterrows():
    plt.text(row["Team Revenue (millions)"], row["win_percentage"], row["Team"], fontsize=8, ha='right')

plt.xlabel("Team Revenue (millions)")
plt.ylabel("Winning Percentage")
plt.title(f"NBA Team Winning % vs. Revenue ({latest_season})")
plt.grid(True, linestyle='--', alpha=0.5)
plt.show()

# --- Correlation coefficient ---
correlation = merged_df["Team Revenue (millions)"].corr(merged_df["win_percentage"])
print(f"Correlation between revenue and win percentage ({latest_season}): {correlation:.3f}")

# --- Bar chart: All Teams by Winning Percentage ---
sorted_win = merged_df.sort_values("win_percentage", ascending=False)

plt.figure(figsize=(12,6))
plt.bar(sorted_win["Team"], sorted_win["win_percentage"], color="green", alpha=0.7)
plt.title(f"Winning Percentage of All Teams ({latest_season})")
plt.ylabel("Winning Percentage")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.show()

# --- Bar chart: All Teams by Revenue ---
sorted_revenue = merged_df.sort_values("Team Revenue (millions)", ascending=False)

plt.figure(figsize=(12,6))
plt.bar(sorted_revenue["Team"], sorted_revenue["Team Revenue (millions)"], color="blue", alpha=0.7)
plt.title(f"Revenue of All Teams ({latest_season})")
plt.ylabel("Revenue (millions)")
plt.xlabel("Team")
plt.xticks(rotation=45)
plt.show()
