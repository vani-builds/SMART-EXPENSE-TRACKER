
import streamlit as st
import pandas as pd

# Page settings
st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #f5f5f2;
}

.main-title {
    background-color: #17232d;
    color: white;
    padding: 35px;
    text-align: center;
    border-radius: 12px;
    font-size: 38px;
    font-weight: bold;
    margin-bottom: 25px;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #e5e5e5;
    margin-bottom: 12px;
}

h2, h3 {
    color: #263746;
}
</style>
""", unsafe_allow_html=True)

# Initialize expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = []

# Header
st.markdown("""
<div class="main-title">
    💰 Smart Expense Tracker
</div>
""", unsafe_allow_html=True)

st.caption("Manage your money. Track your expenses. Save smarter.")

# Categories
categories = [
    "Food",
    "Transport",
    "Shopping",
    "Entertainment",
    "Education",
    "Room Rent",
    "Others"

]

# Add expense section
st.header("➕ Add New Expense")

with st.form("expense_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        name = st.text_input("Expense Name")

    with col2:
        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=10.0
        )

    with col3:
        category = st.selectbox(
            "Category",
            categories
        )

    submitted = st.form_submit_button(
        "Add Expense",
        use_container_width=True
    )

    if submitted:
        if name.strip() and amount > 0:
            st.session_state.expenses.append({
                "Name": name,
                "Amount": amount,
                "Category": category
            })
            st.success("Expense added successfully!")
        else:
            st.warning("Enter a valid name and amount.")

# Convert records into DataFrame
df = pd.DataFrame(st.session_state.expenses)

st.divider()

# Dashboard
st.header("📊 Expense Dashboard")

if not df.empty:

    total = df["Amount"].sum()
    count = len(df)
    average = total / count

    # Summary cards
    c1, c2, c3 = st.columns(3)

    c1.metric("💰 Total Expenses", f"₹{total:,.2f}")
    c2.metric("🧾 Transactions", count)
    c3.metric("📈 Average Expense", f"₹{average:,.2f}")

    st.divider()

    # Category-wise spending
    st.subheader("📂 Category-wise Spending")

    category_total = (
        df.groupby("Category")["Amount"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(category_total)

    # Category cards
    st.subheader("Expense Categories")

    columns = st.columns(3)

    for i, (cat, value) in enumerate(category_total.items()):
        with columns[i % 3]:
            st.markdown(
                f"""
                <div class="card">
                    <h3>{cat}</h3>
                    <h2>₹{value:,.2f}</h2>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.divider()

    # Expense history
    st.subheader("📋 Expense History")
    st.dataframe(df, use_container_width=True)

    # Download records
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Expense Report",
        data=csv,
        file_name="expense_report.csv",
        mime="text/csv"
    )

else:
    st.info("No expenses yet. Add your first expense!")

    st.metric("Total Expenses", "₹0.00")
