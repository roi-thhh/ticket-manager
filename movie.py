import streamlit as st
import pandas as pd
import os

# Create a local database (CSV file) if it doesn't exist
DATA_FILE = "movie_tickets.csv"
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Name", "Phone", "Action", "Ticket_Count"])
    df.to_csv(DATA_FILE, index=False)

def save_data(name, phone, action, count):
    new_data = pd.DataFrame([{"Name": name, "Phone": phone, "Action": action, "Ticket_Count": count}])
    new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
    st.success(f"Success! Your request to {action} {count} ticket(s) has been recorded.")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to:", ["Home", "Refund Tickets", "Buy Tickets", "Admin Dashboard"])

# 1. HOME PAGE
if page == "Home":
    st.title("Welcome to the Movie Ticket Portal")
    st.write("Please use the sidebar on the left to navigate to the Refund or Buy pages.")

# 2. REFUND PAGE
elif page == "Refund Tickets":
    st.title("Refund Tickets")
    with st.form("refund_form"):
        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        tickets = st.selectbox("Number of tickets to refund", list(range(1, 16)))
        submit = st.form_submit_button("Submit Refund Request")
        if submit and name and phone:
            save_data(name, phone, "Refund", tickets)

# 3. BUY PAGE
elif page == "Buy Tickets":
    st.title("Buy New Tickets")
    with st.form("buy_form"):
        name = st.text_input("Full Name")
        phone = st.text_input("Phone Number")
        tickets = st.selectbox("Number of tickets to buy", list(range(1, 16)))
        submit = st.form_submit_button("Submit Purchase Request")
        if submit and name and phone:
            save_data(name, phone, "Buy", tickets)

# 4. ADMIN DASHBOARD
elif page == "Admin Dashboard":
    st.title("Admin Dashboard")
    # A simple password check so not everyone can see the data
    password = st.text_input("Enter Admin Password", type="password")
    
    if password == "admin123": # Change this password!
        df = pd.read_csv(DATA_FILE)
        
        st.subheader("Current Statistics")
        refunds = df[df["Action"] == "Refund"]["Ticket_Count"].sum()
        buys = df[df["Action"] == "Buy"]["Ticket_Count"].sum()
        
        col1, col2 = st.columns(2)
        col1.metric("Total Tickets to Refund", refunds)
        col2.metric("Total New Tickets to Buy", buys)
        
        st.subheader("Detailed Records")
        st.dataframe(df)
        st.divider() # Adds a nice visual line
        st.subheader("Database Management")
        
        # A button to clear the database
        if st.button("🚨 Clear All Data"):
            # Overwrite the file with just the empty headers
            empty_df = pd.DataFrame(columns=["Name", "Phone", "Action", "Ticket_Count"])
            empty_df.to_csv(DATA_FILE, index=False)
            st.success("Database has been successfully reset!")
            st.rerun() # Refreshes the page to show the empty table
