import fastf1
import matplotlib.pyplot as plt

# Enable cache
fastf1.Cache.enable_cache('./cache')

print("Loading race session...")

# Load Monaco GP race
session = fastf1.get_session(2024, 'Monaco', 'R')
session.load()

# Get all laps
laps = session.laps

# Select Verstappen laps only
verstappen = laps.pick_drivers('VER')

# Remove inaccurate laps
verstappen = verstappen.pick_quicklaps()

# Convert lap times to seconds
lap_times = verstappen['LapTime'].dt.total_seconds()

# Tire age
tire_life = verstappen['TyreLife']

# Plot graph
plt.figure(figsize=(10, 6))

plt.plot(
    tire_life,
    lap_times,
    marker='o'
)

plt.xlabel('Tire Life (Laps)')
plt.ylabel('Lap Time (Seconds)')
plt.title('Tire Degradation Analysis - Verstappen')

plt.grid(True)

plt.show()