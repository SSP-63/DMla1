import pandas as pd

# Read Excel file
df = pd.read_excel("laptop.xlsx")  # <-- change filename as needed

# Ensure correct column names
df.columns = ["Laptop", "Boys", "Girls"]

# Calculate total per row
df["Total"] = df["Boys"] + df["Girls"]

# Column totals
total_boys = df["Boys"].sum()
total_girls = df["Girls"].sum()
grand_total = df["Total"].sum()

# Prepare results
output_rows = []
for _, row in df.iterrows():
    laptop = row["Laptop"]
    boys_count = row["Boys"]
    girls_count = row["Girls"]
    total_count = row["Total"]

    boys_twt = (boys_count / total_count) * 100
    boys_dwt = (boys_count / total_boys) * 100

    girls_twt = (girls_count / total_count) * 100
    girls_dwt = (girls_count / total_girls) * 100

    output_rows.append([
        laptop,
        boys_count, f"{boys_twt:.2f}%", f"{boys_dwt:.2f}%",
        girls_count, f"{girls_twt:.2f}%", f"{girls_dwt:.2f}%",
        total_count
    ])

# Add totals row
output_rows.append([
    "Total",
    total_boys, "100%", "100%",
    total_girls, "100%", "100%",
    grand_total
])

# Create final DataFrame
final_df = pd.DataFrame(output_rows, columns=[
    "Laptop", "Boys", "Twt", "Dwt", "Girls", "Twt", "Dwt", "Total"
])

# Save output to Excel
final_df.to_excel("laptops_output.xlsx", index=False)

print(final_df)
