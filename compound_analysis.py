import fastf1
import matplotlib.pyplot as plt

# Enable cache
fastf1.Cache.enable_cache('./cache')

print("Loading session...")

# Load Monaco GP race
session = fastf1.get_session(2024, 'Monaco', 'R')
session.load()

# Get laps
laps = session.laps.pick_quicklaps()

# Pick Verstappen data
verstappen = laps.pick_drivers('VER')

# Tire compounds
soft = verstappen[verstappen['Compound'] == 'SOFT']
medium = verstappen[verstappen['Compound'] == 'MEDIUM']
hard = verstappen[verstappen['Compound'] == 'HARD']

# Plot
plt.figure(figsize=(12, 6))

# Soft
plt.plot(
    soft['TyreLife'],
    soft['LapTime'].dt.total_seconds(),
    label='Soft'
)

# Medium
plt.plot(
    medium['TyreLife'],
    medium['LapTime'].dt.total_seconds(),
    label='Medium'
)

# Hard
plt.plot(
    hard['TyreLife'],
    hard['LapTime'].dt.total_seconds(),
    label='Hard'
)

# Labels
plt.xlabel('Tire Life')
plt.ylabel('Lap Time (seconds)')
plt.title('Tire Compound Performance Comparison')

plt.legend()
plt.grid(True)

plt.show()