import json
import streamlit as st
from agent import responder

st.title("Centro de control ferroviario")

t1, t2, t3 = st.tabs(["Panel", "Consulta", "Monitorizacion"])

with t1:
    st.write("Alertas")
    try:
        alertas = json.load(open("data/alerts.json"))
        st.dataframe(alertas)
    except:
        st.write("no hay alertas aun")
    st.write("Trenes")
    try:
        trenes = json.load(open("data/trains.json"))
        st.dataframe(trenes)
    except:
        st.write("no hay trenes aun")

with t2:
    st.write("Pregunta lo que quieras sobre la red")
    if "chat" not in st.session_state:
        st.session_state.chat = []
    for m in st.session_state.chat:
        with st.chat_message(m["rol"]):
            st.write(m["texto"])
    q = st.chat_input("tu pregunta")
    if q:
        st.session_state.chat.append({"rol": "user", "texto": q})
        with st.chat_message("user"):
            st.write(q)
        r = responder(q)
        with st.chat_message("assistant"):
            st.write(r["respuesta"])
            if r["fuentes"]:
                st.caption("fuentes: " + ", ".join(r["fuentes"]))
        st.session_state.chat.append({"rol": "assistant", "texto": r["respuesta"]})

with t3:
    st.write("Metricas")
    try:
        m = json.load(open("data/metrics.json"))
        st.json(m)
    except:
        st.write("sin metricas todavia")
