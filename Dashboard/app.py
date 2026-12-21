import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.models.anomaly_detection import detect_anomalies  # noqa: E402

st.set_page_config(
    page_title="Predictive Maintenance Intelligence",
    page_icon="🏭",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 15% 15%, rgba(93,77,180,.22), transparent 28%),
        radial-gradient(circle at 85% 8%, rgba(0,175,220,.16), transparent 25%),
        radial-gradient(2px 2px at 20px 30px, white 50%, transparent 100%),
        radial-gradient(1px 1px at 100px 90px, #cceaff 50%, transparent 100%),
        linear-gradient(135deg,#050816,#101a35 55%,#080d20);
    background-size:auto,auto,190px 190px,250px 250px,auto;
    background-attachment:fixed;
}
.block-container {padding-top:2rem;}
section[data-testid="stSidebar"] {
    background:rgba(7,14,32,.95);
}
div[data-testid="stMetric"] {
    background:rgba(25,40,75,.75);
    border:1px solid rgba(100,180,255,.3);
    border-radius:16px;
    padding:16px;
}
h1,h2,h3 {color:#e5edff !important;}
</style>
""", unsafe_allow_html=True)

DATA_FILE = ROOT / "data" / "sample" / "sensor_readings.csv"

st.title("🏭 Predictive Maintenance Intelligence")
st.caption("Industrial Machine Intelligence & Monitoring Platform")

if not DATA_FILE.exists():
    st.error("Sensor dataset not found.")
    st.stop()

df = pd.read_csv(DATA_FILE)

required = [
    "machine_id", "timestamp", "temperature_c",
    "vibration_mm_s", "pressure_bar",
    "rotational_speed_rpm", "workload_pct"
]

missing = [c for c in required if c not in df.columns]

if missing:
    st.error(f"Missing columns: {missing}")
    st.stop()

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df = df.dropna(subset=["timestamp"])

try:
    df = detect_anomalies(df)
except ValueError as error:
    st.error(str(error))
    st.stop()

st.sidebar.title("Control Centre")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Machine Monitoring", "Anomaly Detection", "Dataset"]
)

machines = sorted(df["machine_id"].unique())

selected = st.sidebar.selectbox(
    "Select Machine",
    ["All Machines"] + machines
)

view = df if selected == "All Machines" else df[df["machine_id"] == selected]

if page == "Overview":

    st.header("Fleet Overview")

    a, b, c, d = st.columns(4)

    a.metric("Total Machines", df["machine_id"].nunique())
    b.metric("Sensor Readings", len(df))
    c.metric("Anomalies", int((df["anomaly_label"] == -1).sum()))
    d.metric(
        "Average Temperature",
        f"{df['temperature_c'].mean():.2f} °C"
    )

    st.subheader("Sensor Distribution")

    sensor = st.selectbox(
        "Choose sensor",
        [
            "temperature_c",
            "vibration_mm_s",
            "pressure_bar",
            "rotational_speed_rpm",
            "workload_pct"
        ]
    )

    fig = px.histogram(
        view,
        x=sensor,
        title=f"{sensor} distribution"
    )

    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

elif page == "Machine Monitoring":

    st.header("Individual Machine Monitoring")

    if selected == "All Machines":
        st.info("Choose a machine from the sidebar.")
    else:
        latest = view.sort_values("timestamp").iloc[-1]

        a, b, c = st.columns(3)

        a.metric("Temperature", f"{latest['temperature_c']:.2f} °C")
        b.metric("Vibration", f"{latest['vibration_mm_s']:.2f} mm/s")
        c.metric("Pressure", f"{latest['pressure_bar']:.2f} bar")

        sensor = st.selectbox(
            "Select sensor trend",
            [
                "temperature_c",
                "vibration_mm_s",
                "pressure_bar",
                "rotational_speed_rpm",
                "workload_pct"
            ]
        )

        fig = px.line(
            view.sort_values("timestamp"),
            x="timestamp",
            y=sensor,
            markers=True
        )

        fig.update_layout(template="plotly_dark")
        st.plotly_chart(fig, use_container_width=True)

elif page == "Anomaly Detection":

    st.header("AI Anomaly Detection")

    st.warning(
        "Anomaly flags identify unusual sensor patterns. "
        "They do not confirm machine failure."
    )

    anomalies = view[view["anomaly_label"] == -1]

    st.metric("Flagged Readings", len(anomalies))

    fig = px.scatter(
        view,
        x="timestamp",
        y="vibration_mm_s",
        color=view["anomaly_label"].map({
            1: "Normal",
            -1: "Anomaly"
        }),
        hover_data=["machine_id", "temperature_c", "anomaly_score"],
        title="Machine Vibration Anomaly Analysis"
    )

    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Flagged Observations")
    st.dataframe(anomalies, use_container_width=True)

elif page == "Dataset":

    st.header("Sensor Dataset")
    st.dataframe(view, use_container_width=True)

st.divider()
st.caption(
    "Portfolio demonstration | Synthetic sensor data | "
    "AI anomaly detection | Not a certified safety system"
)
