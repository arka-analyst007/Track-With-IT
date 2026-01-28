import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Initialize the session state for expenses if it doesn't exist
if 'expenses' not in st.session_state:
    st.session_state.expenses = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Description'])

# Function to add a new expense
def add_expense(date, category, amount, description):
    new_expense = pd.DataFrame([[date, category, amount, description]], 
                               columns=['Date', 'Category', 'Amount', 'Description'])
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

# Function to save expenses to a CSV file
def save_expenses():
    st.session_state.expenses.to_csv('expenses.csv', index=False)
    st.success("Expense saved successfully!")

# Function to load expenses from a CSV file
def load_expenses():
    uploaded_file = st.sidebar.file_uploader("Choose a CSV file", type="csv")
    if uploaded_file is not None:
        st.session_state.expenses = pd.read_csv(uploaded_file)
        st.sidebar.success("Expenses Loaded!")

# Function to visualize expenses using a bar plot
def visualize_expenses():
    if not st.session_state.expenses.empty:
        fig, ax = plt.subplots()
        sns.barplot(data=st.session_state.expenses, x='Category', y='Amount', ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)
    else:
        st.warning("No expenses to visualize!")

# --- UI Layout ---
st.title("Track With IT Expense Tracker for IOCL Workers ")

# Sidebar for Input Fields
with st.sidebar:
    st.header("Add Expense")
    date = st.date_input("Date")
    category = st.selectbox("Category", ["Food", "Transport", "Entertainment", "Utilities", "Other"])
    amount = st.number_input("Amount", min_value=0.0, format="%f")
    description = st.text_input("Description")
    
    if st.button("Add"):
        add_expense(date, category, amount, description)
        st.success("Expense Added")

    st.header("File Operations")
    if st.button("Save Expenses"):
        save_expenses()
    
    load_expenses()

# Main Page Display
st.header("Expenses")
st.write(st.session_state.expenses)

st.header("Visualization")
if st.button("Visualize"):
    visualize_expenses()