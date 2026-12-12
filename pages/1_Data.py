import streamlit as st
from pathlib import Path
from app_model.db import connect_db,create_tables
from app_model.records import (
    load_csv,
    get_data_as_dataframe,
    create_record,
    update_record_cases,
    delete_record_by_country,
    CovidData,
)

st.set_page_config(page_title="Data Dashboard",page_icon=":bar_chart",layout="wide")

conn = connect_db()
create_tables(conn)
covid_data = CovidData(conn)


st.title("Data")
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
def require_login():
    if not st.session_state.logged_in:
        st.warning("Please log in to see this page.")
        st.stop()

require_login()
st.title("Protected Dashboard")
raw_csv_path = Path(__file__).resolve().parent.parent / "DATA" / "raw.csv"
try:
    df = covid_data.get_data()
except Exception:
    if raw_csv_path.exists():
        load_csv(conn, raw_csv_path)
        df = covid_data.get_data()
    else:
        st.error("No `records` table or `DATA/raw.csv` found. Run your data loader first.")
        st.stop()
# removing null values
df =  get_data_as_dataframe(conn).dropna(subset=["continent"])
# sidebar filter continent
st.sidebar.header("Filter by Continent")

continents = df["continent"].unique()
selected_continent = st.sidebar.multiselect("Select a continent",options=continents,default=continents)
filtered_df = df[df["continent"].isin(selected_continent)]


#------ Summery numbers
c1,c2,c3 =st.columns(3)
c1.metric("Total Records",len(filtered_df))
c2.metric("Total Cases",int(filtered_df["cases"].sum()))
c3.metric("Total Deaths",int(filtered_df["deaths"].sum()))

# two graphs in two colums----
left,right = st.columns(2)
with left:
    st.subheader("Total cases by continent")
    cases_by_continent = filtered_df.groupby("continent")["cases"].sum().sort_values(ascending=False)
    st.bar_chart(cases_by_continent, color = "blue")

with right:
    st.subheader("Total deaths by continent")
    deaths_by_continent = filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False)
    st.bar_chart(deaths_by_continent, color = "red")
     #   data table in expanded view ----
with st.expander("view data Table"):
    st.dataframe(df)

with st.expander("Manage Records (Create / Update / Delete)"):
    t_create, t_update, t_delete = st.tabs(["Create", "Update", "Delete"])

    with t_create:
        with st.form("create_record_form"):
            c_country = st.text_input("Country")
            c_continent = st.text_input("Continent")
            c_cases = st.number_input("Cases", min_value=0, step=1)
            c_deaths = st.number_input("Deaths", min_value=0, step=1)
            c_pop = st.number_input("Population", min_value=0, step=1)
            if st.form_submit_button("Add Record"):
                if c_country.strip() and c_continent.strip():
                    create_record(conn, c_country.strip(), c_continent.strip(), int(c_cases), int(c_deaths), int(c_pop))
                    st.success(f"Added record for {c_country.strip()}.")
                    st.rerun()
                else:
                    st.error("Country and continent are required.")

    with t_update:
        with st.form("update_record_form"):
            u_country = st.text_input("Country to update")
            u_cases = st.number_input("New Cases", min_value=0, step=1, key="u_cases")
            u_deaths = st.number_input("New Deaths", min_value=0, step=1, key="u_deaths")
            if st.form_submit_button("Update Record"):
                updated = update_record_cases(conn, u_country.strip(), int(u_cases), int(u_deaths))
                if updated:
                    st.success(f"Updated {updated} record(s) for {u_country.strip()}.")
                    st.rerun()
                else:
                    st.warning("No matching country found.")

    with t_delete:
        with st.form("delete_record_form"):
            d_country = st.text_input("Country to delete")
            if st.form_submit_button("Delete Record"):
                deleted = delete_record_by_country(conn, d_country.strip())
                if deleted:
                    st.success(f"Deleted {deleted} record(s) for {d_country.strip()}.")
                    st.rerun()
                else:
                    st.warning("No matching country found.")