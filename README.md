# Library Book Usage Analysis

Python data-analysis project that studies library borrowing records and usage patterns.

## Features
- Total borrowings, unique books, active users and categories
- Most popular books and most active users
- Monthly borrowing trends
- Frequently borrowed categories
- Category filter, records table and CSV download (Streamlit dashboard)
- Chart images saved to `charts/` (Matplotlib script)

## Files
- `app.py` - Streamlit + Plotly interactive dashboard
- `library_analysis.py` - Pandas + Matplotlib analysis, saves charts to `charts/`
- `library_records.csv` - borrowing dataset (Book_ID, Book_Name, Category, User_ID, User_Name, Borrow_Date, Return_Date)
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
python library_analysis.py
streamlit run app.py
```
