import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src.infrastructure.di_container import build_container

st.set_page_config(page_title="Skill Demand Predictor", layout="wide")
st.title("Skill Demand Predictor Dashboard")

# Dependency Container
container = build_container()

tab1, tab2, tab3 = st.tabs(["Análisis de Mercado", "Predicciones", "LMS Corporativo"])

with tab1:
    st.header("Análisis de Tendencias de Mercado")
    fixture_path = Path("tests/fixtures/sample_postings.json")
    if fixture_path.exists():
        postings = pd.DataFrame(json.loads(fixture_path.read_text(encoding="utf-8")))
    else:
        postings = pd.DataFrame(columns=["industry", "country", "posted_at", "skills_raw"])

    industry = st.selectbox("Industria", ["All"] + sorted(postings.get("industry", pd.Series(dtype=str)).dropna().unique().tolist()))
    country = st.selectbox("País", ["All"] + sorted(postings.get("country", pd.Series(dtype=str)).dropna().unique().tolist()))

    filtered = postings.copy()
    if industry != "All":
        filtered = filtered[filtered["industry"] == industry]
    if country != "All":
        filtered = filtered[filtered["country"] == country]

    if not filtered.empty and "skills_raw" in filtered.columns:
        counts = filtered.explode("skills_raw").groupby("skills_raw").size().sort_values(ascending=False).head(10).reset_index(name="count")
        fig_top = px.bar(counts, x="count", y="skills_raw", orientation="h", title="Top 10 habilidades en auge")
        st.plotly_chart(fig_top, use_container_width=True)
    else:
        st.info("No hay datos suficientes para mostrar el análisis de mercado.")

with tab2:
    st.header("Predicciones de Demanda")
    summary_path = Path("data/models/training_summary.json")
    if summary_path.exists():
        st.subheader("Resumen de entrenamiento de modelos")
        st.json(json.loads(summary_path.read_text(encoding="utf-8")))
    else:
        st.info("No se han encontrado modelos entrenados. Ejecute el proceso de entrenamiento primero.")

with tab3:
    st.header("Módulo LMS Corporativo")
    st.subheader("Rutas de Reskilling y Upskilling")
    
    lms_repo = container["lms_repo"]
    roles = lms_repo.list_roles()
    
    if roles:
        role_names = {r.name: r.id for r in roles}
        selected_role_name = st.selectbox("Seleccione un Puesto de Trabajo", list(role_names.keys()))
        selected_role_id = role_names[selected_role_name]
        
        if st.button("Generar Plan de Reskilling"):
            recommend_use_case = container["recommend_reskilling"]
            recommendations = recommend_use_case.execute(selected_role_id)
            
            if "error" not in recommendations:
                st.write(f"### Plan para: {recommendations['role_name']} ({recommendations['department']})")
                if recommendations["reskilling_path"]:
                    for item in recommendations["reskilling_path"]:
                        with st.expander(f"Skill Emergente: {item['skill_name']}"):
                            st.write(f"**Tendencia detectada:** {item['trend']}")
                            st.write("**Cursos recomendados:**")
                            for course in item["suggested_courses"]:
                                st.write(f"- {course['title']} ({course['provider']})")
                else:
                    st.success("Este rol ya cuenta con las habilidades más demandadas del mercado.")
            else:
                st.error(recommendations["error"])
    else:
        st.warning("No hay roles definidos en el sistema. Ejecute el script de seed data.")

    st.divider()
    st.subheader("Priorización de Inversión en Capacitación")
    if st.button("Analizar Prioridad de Cursos"):
        prioritize_use_case = container["prioritize_training"]
        prioritized_courses = prioritize_use_case.execute()
        
        if prioritized_courses:
            df_courses = pd.DataFrame(prioritized_courses)
            fig_courses = px.bar(df_courses, x="score", y="course_title", orientation="h", 
                                title="Cursos con mayor impacto proyectado (basado en demanda de skills)")
            st.plotly_chart(fig_courses, use_container_width=True)
            st.table(df_courses)
        else:
            st.info("No hay datos de predicciones suficientes para priorizar cursos.")
