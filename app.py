import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Hospital Patient Analytics Dashboard", page_icon="🏥", layout="wide")

DATA_PATH = Path(__file__).parent / "data" / "hospital_patient_records.csv"

# ---------- Styling ----------
st.markdown("""
<style>
    .stApp { background: #111111; color: #f4f4f5; }
    [data-testid="stSidebar"] { background: #20201e; }
    [data-testid="stMetric"] { background: #1c1c1c; border: 1px solid #343434; padding: 17px 18px; border-radius: 12px; }
    [data-testid="stMetricLabel"] { color: #b8b8b8; }
    [data-testid="stMetricValue"] { color: #f8f8f8; }
    h1, h2, h3 { color: #f5f5f5; }
    div[data-testid="stDataFrame"] { border: 1px solid #343434; border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH, parse_dates=["Admission_Date"])

try:
    df = load_data()
except FileNotFoundError:
    st.error("Dataset not found. Make sure data/hospital_patient_records.csv is included in the project.")
    st.stop()

st.sidebar.title("Dashboard Filters")
st.sidebar.caption("Filter the patient records and all dashboard visuals.")
departments = sorted(df["Department"].dropna().unique().tolist())
genders = sorted(df["Gender"].dropna().unique().tolist())
selected_departments = st.sidebar.multiselect("Select Department", departments, default=departments)
selected_genders = st.sidebar.multiselect("Select Gender", genders, default=genders)

filtered = df[df["Department"].isin(selected_departments) & df["Gender"].isin(selected_genders)].copy()

st.title("🏥 Hospital Patient Analytics Dashboard")
st.caption("Welcome to Hospital Data Analysis · Explore patient data, discover insights and make data-driven decisions.")

if filtered.empty:
    st.warning("No records match the selected filters. Select at least one department and one gender.")
    st.stop()

# ---------- KPI cards ----------
total_patients = len(filtered)
average_age = filtered["Age"].mean()
treatment_cost = filtered["Treatment_Cost"].sum()
recovery_rate = filtered["Recovery_Rate"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Patients", f"{total_patients:,}")
c2.metric("Average Age", f"{average_age:.1f}")
c3.metric("Treatment Cost", f"₹{treatment_cost:,.0f}")
c4.metric("Recovery Rate", f"{recovery_rate:.1f}%")

st.divider()
st.header("Department-wise Patient Analysis")
left, right = st.columns(2)

with left:
    st.subheader("Patients by Department")
    dept_counts = (filtered.groupby("Department").size().rename("Patients").reset_index()
                   .sort_values("Patients", ascending=False))
    fig_dept = px.bar(dept_counts, x="Department", y="Patients", color="Department",
                      text="Patients", template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_dept.update_layout(showlegend=False, plot_bgcolor="#111111", paper_bgcolor="#111111",
                           margin=dict(l=10, r=10, t=20, b=10), xaxis_title="Department", yaxis_title="Patient count")
    st.plotly_chart(fig_dept, use_container_width=True)

with right:
    st.subheader("Patient Disease Distribution")
    disease_counts = filtered["Disease"].value_counts().rename_axis("Disease").reset_index(name="Patients")
    fig_disease = px.pie(disease_counts, names="Disease", values="Patients", hole=0.05,
                         template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_disease.update_layout(plot_bgcolor="#111111", paper_bgcolor="#111111",
                              margin=dict(l=10, r=10, t=20, b=10), legend_title_text="Disease")
    st.plotly_chart(fig_disease, use_container_width=True)

st.header("Gender Distribution")
gender_counts = filtered["Gender"].value_counts().rename_axis("Gender").reset_index(name="Patients")
fig_gender = px.bar(gender_counts, x="Gender", y="Patients", color="Gender", text="Patients",
                    template="plotly_dark", color_discrete_sequence=["#83c7f5", "#0874ce"])
fig_gender.update_layout(showlegend=False, plot_bgcolor="#111111", paper_bgcolor="#111111",
                         margin=dict(l=10, r=10, t=20, b=10), xaxis_title="Gender", yaxis_title="Patient count")
st.plotly_chart(fig_gender, use_container_width=True)

st.header("Hospital Patient Records")
st.caption(f"Showing {len(filtered):,} patient records based on the selected filters.")
search = st.text_input("Search records by patient ID, doctor, disease or department")
if search.strip():
    mask = filtered.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
    filtered = filtered[mask]

st.dataframe(filtered, use_container_width=True, hide_index=True, height=430)
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered records (CSV)", data=csv,
                   file_name="hospital_patient_records_filtered.csv", mime="text/csv")

st.caption("Demo project · Dataset is synthetic and contains no real patient information. Currency symbol and sample KPI values follow the supplied reference dashboard.")
