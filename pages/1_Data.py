import streamlit as st
from app_model.db import connect_db
from app_model.records import load_csv,get_data_as_dataframe,CovidData

st.set_page_config(page_title="Data Dashboard",page_icon=":bar_chart",layout="wide")

conn = connect_db()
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
df = covid_data.get_data()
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
        st.subheader("Total deths by continent")
        deaths_by_continent = filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False)
        st.bar_chart(deaths_by_continent, color = "red")
        #   data table in expanded view ----
with st.expander("view data Table"):
    st.dataframe(df)