import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Load CSV File ---
filename = input("Enter CSV filename: ")
df = pd.read_csv(filename)

print("\nAvailable columns:", list(df.columns))

# Ask user to choose the numeric column
col = input("Enter the column name for analysis: ")

# Extract data and drop missing values
data = df[col].dropna().tolist()

# Sort data
data_sorted = sorted(data)

# Minimum & Maximum
minimum = data_sorted[0]
maximum = data_sorted[-1]

# Median
n = len(data_sorted)
if n % 2 == 0:
    median = (data_sorted[n//2 - 1] + data_sorted[n//2]) / 2
else:
    median = data_sorted[n//2]

# Q1 (lower half median)
lower_half = data_sorted[:n//2]
if len(lower_half) % 2 == 0:
    q1 = (lower_half[len(lower_half)//2 - 1] + lower_half[len(lower_half)//2]) / 2
else:
    q1 = lower_half[len(lower_half)//2]

# Q3 (upper half median)
upper_half = data_sorted[n//2:]
if len(upper_half) % 2 == 0:
    q3 = (upper_half[len(upper_half)//2 - 1] + upper_half[len(upper_half)//2]) / 2
else:
    q3 = upper_half[len(upper_half)//2]

print("\nFive-Number Summary (from CSV):")
print(f"Minimum   : {minimum}")
print(f"Q1        : {q1}")
print(f"Median    : {median}")
print(f"Q3        : {q3}")
print(f"Maximum   : {maximum}")

# --- Box Plot ---
fig, ax = plt.subplots(figsize=(7,5))

# Draw boxplot
ax.boxplot(data_sorted, vert=True, patch_artist=True,
           boxprops=dict(facecolor="lightblue"))

# Title and labels
ax.set_title(f"Box Plot of {col} with Five-Number Summary")
ax.set_ylabel(col)

# Annotate the five-number summary
positions = {
    "Min": minimum,
    "Q1": q1,
    "Median": median,
    "Q3": q3,
    "Max": maximum
}

for label, value in positions.items():
    ax.text(1.1, value, f"{label} = {value}", 
            verticalalignment='center', fontsize=9, color="black")

plt.show()
