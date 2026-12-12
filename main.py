import streamlit as st
import bcrypt
from app_model.db import connect_db,create_tables
from app_model.records import load_csv,get_data_as_dataframe,CovidData
from app_model.users import register_user,login_user


st.set_page_config(page_title="User Authentication",page_icon=":key",layout="wide")

conn = connect_db()
create_tables(conn)



if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
        st.session_state.logged_in = False


def register(username, password):
    if username in st.session_state.users:
        return False
    password = str(password).encode("utf-8")
    st.session_state.users[username] = bcrypt.hashpw(password, bcrypt.gensalt())
    return True
st.title("Registration Form")

def login(username, password):
    hashed = st.session_state.users.get(username)
    if hashed is None:
        return False
    return bcrypt.checkpw(password.encode(), hashed)
tab1, tab2 = st.tabs(["Registration", "Login"])

with tab1:
    #________User Registeration___

    with st.form("register_form"):
        new_username = st.text_input("Choose a username")
        new_password = st.text_input("Choose a password", type="password")
        submitted = st.form_submit_button("Register")

    if submitted:
        ok, msg = register_user(conn, new_username,new_password)
        if ok:
            st.success(msg)
            if register(new_username, new_password):
                st.success(f"Registered {new_username}.")
        else:
            st.error(msg)
            st.error("That username is already taken.")
with tab2:
    #______User login__
   

    if not st.session_state.logged_in:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            login_submitted = st.form_submit_button("Log in")

        if login_submitted:
            ok,msg = login_user(conn,username,password)
            if ok:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Incorrect login.")
    else:
        st.write("Shared dataset unlocked.") 