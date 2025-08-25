import pandas as pd

# Load CSV (user can supply any dataset)
filename = input("Enter CSV filename: ")
df = pd.read_csv(filename)

# Clean column names
df.columns = df.columns.str.strip().str.lower()
print("\nAvailable columns:", list(df.columns))

while True:
    print("\nChoose OLAP Operation:")
    print("1. Slice (filter one column)")
    print("2. Dice (filter multiple columns)")
    print("3. Roll-up (group by & aggregate)")
    print("4. Drill-down (multi-level group by)")
    print("5. Pivot (reorient data)")
    print("6. Exit")
    opt = int(input("Option: "))

    if opt == 1:   # SLICE
        col = input("Enter column for slicing: ").strip().lower()
        val = input(f"Enter value to filter {col}: ")
        result = df[df[col].astype(str).str.lower() == val.lower()]
        print("\nSliced Data:\n", result)

    elif opt == 2:   # DICE
        k = int(input("How many conditions? "))
        temp = df.copy()
        for i in range(k):
            col = input(f"Condition {i+1} → Column: ").strip().lower()
            val = input(f"Condition {i+1} → Value: ")
            temp = temp[temp[col].astype(str).str.lower() == val.lower()]
        print("\nDiced Data:\n", temp)

    elif opt == 3:   # ROLL-UP
        col = input("Enter column to group by (e.g., category, semester): ").strip().lower()
        agg_col = input("Enter numeric column to aggregate (e.g., sales, marks): ").strip().lower()
        result = df.groupby(col)[agg_col].sum().reset_index()
        print("\nRoll-up Result:\n", result)

    elif opt == 4:   # DRILL-DOWN
        cols = input("Enter columns for drill-down hierarchy (comma-separated): ").lower().split(",")
        cols = [c.strip() for c in cols]
        agg_col = input("Enter numeric column to aggregate: ").strip().lower()
        result = df.groupby(cols)[agg_col].sum().reset_index()
        print("\nDrill-down Result:\n", result)

    elif opt == 5:   # PIVOT
        index_col = input("Enter index column for pivot: ").strip().lower()
        values_col = input("Enter numeric column for values: ").strip().lower()
        columns_col = input("Enter column to spread across columns: ").strip().lower()
        result = df.pivot_table(index=index_col, columns=columns_col, values=values_col, aggfunc='mean')
        print("\nPivot Table:\n", result.round(2))

    elif opt == 6:
        print("Exiting...")
        break

    else:
        print("Invalid option, try again.")
