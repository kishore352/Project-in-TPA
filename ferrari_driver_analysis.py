# ==========================================
# 1. IMPORT LIBRARIES
# ==========================================
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================
# 2. CREATE DRIVER DATASET
# ==========================================
data = {
    "Lap": list(range(1, 11)),
    
    "Lewis_Hamilton": [91.2, 90.8, 91.0, 90.9, 91.1,
                       90.7, 90.8, 91.0, 90.9, 90.6],
    
    "Charles_Leclerc": [90.9, 90.7, 90.8, 90.6, 90.9,
                        90.5, 90.6, 90.8, 90.7, 90.4]
}

df = pd.DataFrame(data)

print(df)

# ==========================================
# 3. AVERAGE LAP TIME
# ==========================================
ham_avg = df["Lewis_Hamilton"].mean()
lec_avg = df["Charles_Leclerc"].mean()

print("\nAverage Lap Time:")
print("Lewis Hamilton:", round(ham_avg, 3))
print("Charles Leclerc:", round(lec_avg, 3))

# ==========================================
# 4. CONSISTENCY (STANDARD DEVIATION)
# ==========================================
ham_std = df["Lewis_Hamilton"].std()
lec_std = df["Charles_Leclerc"].std()

print("\nConsistency (Lower = Better):")
print("Lewis Hamilton:", round(ham_std, 4))
print("Charles Leclerc:", round(lec_std, 4))

# ==========================================
# 5. LINE CHART (LAP BY LAP)
# ==========================================
plt.figure(figsize=(10,5))
plt.plot(df["Lap"], df["Lewis_Hamilton"], marker='o', label="Lewis Hamilton")
plt.plot(df["Lap"], df["Charles_Leclerc"], marker='o', label="Charles Leclerc")

plt.xlabel("Lap")
plt.ylabel("Lap Time (sec)")
plt.title("Ferrari Driver Lap Comparison")
plt.legend()
plt.grid()
plt.show()

# ==========================================
# 6. BAR CHART (AVERAGE LAP TIME)
# ==========================================
plt.figure()
plt.bar(["Hamilton", "Leclerc"], [ham_avg, lec_avg])

plt.ylabel("Average Lap Time")
plt.title("Average Lap Time Comparison")
plt.show()

# ==========================================
# 7. HISTOGRAM
# ==========================================
plt.figure()
plt.hist(df["Lewis_Hamilton"], alpha=0.6, label="Hamilton")
plt.hist(df["Charles_Leclerc"], alpha=0.6, label="Leclerc")

plt.xlabel("Lap Time")
plt.ylabel("Frequency")
plt.title("Lap Time Distribution")
plt.legend()
plt.show()

# ==========================================
# 8. BOXPLOT (CONSISTENCY)
# ==========================================
plt.figure()
sns.boxplot(data=df[["Lewis_Hamilton", "Charles_Leclerc"]])

plt.title("Driver Consistency Comparison")
plt.show()

# ==========================================
# 9. HEAD-TO-HEAD LAP WINS
# ==========================================
ham_wins = 0
lec_wins = 0

for i in range(len(df)):
    if df["Lewis_Hamilton"][i] < df["Charles_Leclerc"][i]:
        ham_wins += 1
    else:
        lec_wins += 1

print("\nHead-to-Head Lap Wins:")
print("Hamilton:", ham_wins)
print("Leclerc:", lec_wins)

# ==========================================
# 10. PIE CHART (LAP WINS SHARE)
# ==========================================
plt.figure()
plt.pie([ham_wins, lec_wins],
        labels=["Hamilton", "Leclerc"],
        autopct='%1.1f%%')

plt.title("Lap Win Percentage")
plt.show()