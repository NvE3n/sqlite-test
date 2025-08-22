import streamlit as st
import sqlite3
import pandas as pd
import os

# --- DB PATH ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "departments.db")

# --- DB FUNCTIONS ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS departments (
                    Department_ID TEXT PRIMARY KEY,
                    Manager_Name TEXT,
                    EPF_Number INTEGER
                )''')
    conn.commit()
    conn.close()

def get_connection():
    return sqlite3.connect(DB_PATH)

def view_all():
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM departments", conn)
    conn.close()
    return df

def add_department(dept_id, manager, epf):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO departments VALUES (?, ?, ?)", (dept_id, manager, epf))
    conn.commit()
    conn.close()

def delete_department(dept_id):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM departments WHERE Department_ID = ?", (dept_id,))
    conn.commit()
    conn.close()

# --- APP START ---
st.set_page_config(page_title="Department CRUD", layout="wide")
st.title("🏢 Department Management System")

# Ensure DB + Table exists
init_db()

menu = ["View", "Add/Update", "Delete"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "View":
    st.subheader("All Departments")
    try:
        df = view_all()
        st.dataframe(df)
    except Exception as e:
        st.error(f"Error: {e}")

elif choice == "Add/Update":
    st.subheader("Add or Update Department")
    col1, col2, col3 = st.columns(3)
    with col1:
        dept_id = st.text_input("Department ID")
    with col2:
        manager = st.text_input("Manager Name")
    with col3:
        epf = st.number_input("EPF Number", min_value=0, step=1, format="%d", value=0)
    
    if st.button("Save"):
        if dept_id.strip() != "":
            add_department(dept_id, manager, epf if epf != 0 else None)
            st.success(f"✅ {dept_id} saved successfully!")
        else:
            st.error("❌ Department ID cannot be empty")

elif choice == "Delete":
    st.subheader("Delete Department")
    df = view_all()
    if not df.empty:
        dept_ids = df["Department_ID"].tolist()
        dept_id = st.selectbox("Select Department", dept_ids)
        if st.button("Delete"):
            delete_department(dept_id)
            st.warning(f"❌ {dept_id} deleted successfully!")
    else:
        st.info("No departments available to delete.")
