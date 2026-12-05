import plotly.express as px
import streamlit as st
from comun import cartera, resumen
from motor import variables, predecir, ofertas

st.set_page_config(page_title="AndesRetail · Segmentos", layout="wide")
st.title("Explorador de clientes de AndesRetail")
df = cartera()
clas, exp = st.tabs(["Clasificar cliente", "Explorar segmentos"])
with clas:
    st.write("Ingresa los acumulados de un cliente y los días desde su última compra.")
    with st.form("rfm"):
        r = st.number_input("Días desde la última compra", min_value=0, value=35)
        f = st.number_input("Compras acumuladas", min_value=1, value=7)
        m = st.number_input("Gasto acumulado (USD)", min_value=0.0, value=514.28)
        enviar = st.form_submit_button("Asignar segmento")
    if enviar:
        g = predecir(dict(zip(variables,[r,f,m])))
        st.success(ofertas[str(g)]["nombre"])
        st.write(resumen(df[df.segmento==g]).iloc[0]["Descripción"])
        st.write("Oferta recomendada", ofertas[str(g)]["oferta"])
with exp:
    ejes = variables + ["Descuento_Promedio_Pct","Puntaje_Satisfaccion","Antiguedad_Meses"]
    x = st.selectbox("Eje horizontal", ejes)
    y = st.selectbox("Eje vertical", [c for c in ejes if c!=x],index=1)
    st.plotly_chart(px.scatter(df.dropna(subset=[x,y]),x=x,y=y,color="Perfil",
        hover_data=["Pais","Canal_Principal"],opacity=.66),use_container_width=True)
    st.caption("Cada punto es un cliente. Se muestran los clientes con ambos valores observados.")
    st.dataframe(resumen(df),hide_index=True)
