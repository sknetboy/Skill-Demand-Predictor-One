import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Skill Demand Predictor", layout="wide")
st.title("Skill Demand Predictor Dashboard")

summary_path = Path("data/models/training_summary.json")
fixture_path = Path("tests/fixtures/sample_postings.json")
if fixture_path.exists():
    postings = pd.DataFrame(json.loads(fixture_path.read_text(encoding="utf-8")))
else:
    postings = pd.DataFrame(columns=["industry", "country", "posted_at"])

industry = st.sidebar.selectbox("Industria", ["All"] + sorted(postings.get("industry", pd.Series(dtype=str)).dropna().unique().tolist()))
country = st.sidebar.selectbox("País", ["All"] + sorted(postings.get("country", pd.Series(dtype=str)).dropna().unique().tolist()))

filtered = postings.copy()
if industry != "All":
    filtered = filtered[filtered["industry"] == industry]
if country != "All":
    filtered = filtered[filtered["country"] == country]

counts = filtered.explode("skills_raw").groupby("skills_raw").size().sort_values(ascending=False).head(10).reset_index(name="count") if not filtered.empty else pd.DataFrame({"skills_raw": [], "count": []})
fig_top = px.bar(counts, x="count", y="skills_raw", orientation="h", title="Top 10 habilidades en auge")
st.plotly_chart(fig_top, use_container_width=True)

fig_decline = px.bar(counts.sort_values("count"), x="count", y="skills_raw", orientation="h", title="Top 10 habilidades en declive")
st.plotly_chart(fig_decline, use_container_width=True)

heat = filtered.explode("skills_raw").assign(category="technical").groupby(["industry", "category"]).size().reset_index(name="count") if not filtered.empty else pd.DataFrame({"industry": [], "category": [], "count": []})
fig_heat = px.density_heatmap(heat, x="industry", y="category", z="count", title="Heatmap industria × categoría")
st.plotly_chart(fig_heat, use_container_width=True)

if summary_path.exists():
    st.subheader("Resumen de entrenamiento")
    st.json(json.loads(summary_path.read_text(encoding="utf-8")))
