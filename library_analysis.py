import pandas as pd
import matplotlib.pyplot as plt
import os

# Load library borrowing data
data = pd.read_csv("library_records.csv")
data["Borrow_Date"] = pd.to_datetime(data["Borrow_Date"])
os.makedirs("charts", exist_ok=True)

print("======================================")
print("   LIBRARY BOOK USAGE ANALYSIS")
print("======================================")
print("\nTotal Borrowing Records:", len(data))
print("Total Unique Books:", data["Book_Name"].nunique())
print("Total Unique Users:", data["User_Name"].nunique())
print("Total Categories:", data["Category"].nunique())

def chart(series, title, xlabel, filename, kind="bar"):
    print(f"\n--- {title.upper()} ---")
    print(series)
    plt.figure(figsize=(8, 5))
    if kind == "line":
        series.plot(kind="line", marker="o")
        plt.grid(True)
    else:
        series.plot(kind="bar")
    plt.title(title); plt.xlabel(xlabel); plt.ylabel("Number of Borrowings")
    plt.xticks(rotation=45, ha="right"); plt.tight_layout()
    plt.savefig(f"charts/{filename}"); plt.close()

# 1. Popular Books
chart(data["Book_Name"].value_counts(), "Most Popular Books", "Book Name", "popular_books.png")
# 2. Active Users
chart(data["User_Name"].value_counts(), "Most Active Library Users", "User Name", "active_users.png")
# 3. Monthly Borrowing Trends
data["Month"] = data["Borrow_Date"].dt.to_period("M").astype(str)
chart(data["Month"].value_counts().sort_index(), "Monthly Library Borrowing Trends", "Month", "monthly_trends.png", kind="line")
# 4. Popular Categories
chart(data["Category"].value_counts(), "Most Frequently Borrowed Categories", "Category", "popular_categories.png")

print("\n======================================")
print("Analysis completed successfully!")
print("Charts have been saved in the charts folder.")
print("======================================")
