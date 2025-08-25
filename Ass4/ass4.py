import pandas as pd

# Load CSV file
filename = input("Enter CSV filename: ")
df = pd.read_csv(filename)

print("\nAvailable columns:", list(df.columns))

# Ask user to choose columns
category_col = input("Enter column name for Category (e.g., Laptop/Brand): ").strip()
class1_col = input("Enter first class column (Target Class, e.g., Boys): ").strip()
class2_col = input("Enter second class column (Contrasting Class, e.g., Girls): ").strip()

# Clean column names
df.columns = df.columns.str.strip()

# Calculate totals
df["Total"] = df[class1_col] + df[class2_col]
total_class1 = df[class1_col].sum()
total_class2 = df[class2_col].sum()
grand_total = df["Total"].sum()

# Prepare results
output_rows = []
for _, row in df.iterrows():
    cat = row[category_col]
    c1 = row[class1_col]
    c2 = row[class2_col]
    total = row["Total"]

    # T-weight and D-weight for Class1
    c1_twt = (c1 / total) * 100 if total > 0 else 0
    c1_dwt = (c1 / total_class1) * 100 if total_class1 > 0 else 0

    # T-weight and D-weight for Class2
    c2_twt = (c2 / total) * 100 if total > 0 else 0
    c2_dwt = (c2 / total_class2) * 100 if total_class2 > 0 else 0

    output_rows.append([
        cat,
        c1, f"{c1_twt:.2f}%", f"{c1_dwt:.2f}%",
        c2, f"{c2_twt:.2f}%", f"{c2_dwt:.2f}%",
        total
    ])

# Add totals row
output_rows.append([
    "Total",
    total_class1, "100%", "100%",
    total_class2, "100%", "100%",
    grand_total
])

# Create final DataFrame
final_df = pd.DataFrame(output_rows, columns=[
    category_col,
    class1_col, "Twt", "Dwt",
    class2_col, "Twt", "Dwt",
    "Total"
])

# Save output to CSV
output_file = "twt_dwt_output.csv"
final_df.to_csv(output_file, index=False)

print("\n Twt and Dwt Results:\n")
print(final_df)
print(f"\nResults saved to {output_file}")
