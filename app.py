import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Library Book Usage Analysis project", layout="wide")
st.markdown("""
<style>
    .main-title { font-size: 38px; font-weight: bold; text-align: center; margin-bottom: 10px; }
    .subtitle { text-align: center; color: #666; font-size: 18px; margin-bottom: 30px; }
    .metric-card { padding: 20px; border-radius: 12px; background-color: #f5f7fa; text-align: center; }
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="main-title">Library Book Usage Analysis Project</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Analyze library borrowing records and usage patterns</div>', unsafe_allow_html=True)

try:
    data = pd.read_csv("library_records.csv")
except FileNotFoundError:
    st.error("library_records.csv was not found. Please keep it in the same folder as app.py.")
    st.stop()

data["Borrow_Date"] = pd.to_datetime(data["Borrow_Date"])
data["Month"] = data["Borrow_Date"].dt.to_period("M").astype(str)

st.sidebar.title(" Filters")
categories = ["All"] + sorted(data["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)
filtered_data = data[data["Category"] == selected_category] if selected_category != "All" else data.copy()

col1, col2, col3, col4 = st.columns(4)
col1.metric(" Total Borrowings", len(filtered_data))
col2.metric(" Books", filtered_data["Book_Name"].nunique())
col3.metric(" Active Users", filtered_data["User_Name"].nunique())
col4.metric(" Categories", filtered_data["Category"].nunique())
st.divider()

def counts(column, name):
    df = filtered_data[column].value_counts().reset_index()
    df.columns = [column, "Borrowings"]
    return df

st.subheader(" Most Popular Books")
fig = px.bar(counts("Book_Name", "Book_Name"), x="Book_Name", y="Borrowings",
             title="Book Borrowing Frequency", text="Borrowings")
fig.update_layout(xaxis_title="Book Name", yaxis_title="Number of Borrowings")
st.plotly_chart(fig, use_container_width=True)

st.subheader(" Most Active Users")
fig = px.bar(counts("User_Name", "User_Name"), x="User_Name", y="Borrowings",
             title="User Borrowing Activity", text="Borrowings")
fig.update_layout(xaxis_title="User Name", yaxis_title="Number of Borrowings")
st.plotly_chart(fig, use_container_width=True)

st.subheader(" Monthly Borrowing Trends")
monthly = filtered_data["Month"].value_counts().sort_index().reset_index()
monthly.columns = ["Month", "Borrowings"]
fig = px.line(monthly, x="Month", y="Borrowings", markers=True,
              title="Monthly Library Borrowing Trend")
fig.update_layout(xaxis_title="Month", yaxis_title="Number of Borrowings")
st.plotly_chart(fig, use_container_width=True)

st.subheader(" Frequently Borrowed Categories")
fig = px.pie(counts("Category", "Category"), names="Category", values="Borrowings",
             title="Borrowing Distribution by Category")
st.plotly_chart(fig, use_container_width=True)

st.subheader(" Library Borrowing Records")
st.dataframe(filtered_data[["Book_ID", "Book_Name", "Category", "User_ID",
                            "User_Name", "Borrow_Date", "Return_Date"]],
             use_container_width=True)
st.download_button(label=" Download Filtered Records",
                   data=filtered_data.to_csv(index=False),
                   file_name="library_filtered_records.csv", mime="text/csv")
st.divider()
st.markdown("<center>Library Book Usage Analysis Project | Python + Pandas + Streamlit</center>",
            unsafe_allow_html=True)
