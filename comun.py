import pandas as pd
import streamlit as st
from motor import ROOT, ofertas, perfil

@st.cache_data
def cartera():
    df = pd.read_csv(ROOT / "cartera.csv")
    df["Perfil"] = df["segmento"].map({int(k):v["nombre"] for k,v in ofertas.items()})
    return df

def resumen(df):
    tabla = df.groupby(["segmento", "Perfil"]).agg(
        Clientes=("Perfil","size"), Recencia_Dias=("Recencia_Dias","mean"),
        Frecuencia_Compras=("Frecuencia_Compras","mean"), Gasto_Total_USD=("Gasto_Total_USD","mean"),
        Satisfaccion=("Puntaje_Satisfaccion","mean"), Respuestas=("Puntaje_Satisfaccion","count")).reset_index()
    tabla["Descripción"] = tabla.apply(perfil, axis=1)
    tabla["Oferta"] = tabla.segmento.map({int(k):v["oferta"] for k,v in ofertas.items()})
    return tabla
