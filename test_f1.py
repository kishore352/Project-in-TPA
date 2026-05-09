import fastf1
import pandas as pd

# Enable cache
fastf1.Cache.enable_cache('./cache')

print("Loading session...")

# Load Monaco GP Race
session = fastf1.get_session(2024, 'Monaco', 'R')
session.load()

print("Session loaded successfully!")

# Get laps
laps = session.laps

# Print first rows
print(laps.head())

# Print columns
print("\nColumns:")
print(laps.columns)