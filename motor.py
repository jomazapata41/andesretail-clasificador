from pathlib import Path
import json
import math
import pickle

ROOT = Path(__file__).resolve().parent
with (ROOT / "preprocesamiento.pkl").open("rb") as f:
    prep = pickle.load(f)
with (ROOT / "modelo_kmeans.pkl").open("rb") as f:
    model = pickle.load(f)
ofertas = json.loads((ROOT / "ofertas.json").read_text(encoding="utf8"))
variables = prep["variables"]
assert variables == model["variables"]

def predecir(datos):
    z = []
    for campo in variables:
        valor = datos[campo]
        x = float(prep["medianas"][campo] if valor in ("", None) else valor)
        if not math.isfinite(x) or x < 0:
            raise ValueError("Use cantidades finitas mayores o iguales a cero.")
        z.append((math.log1p(x) - prep["medias"][campo]) / prep["escalas"][campo])
    return 1 + min(range(len(model["centros"])), key=lambda i: math.dist(z, model["centros"][i]))

def perfil(fila):
    return (f"Compra cada perfil: {fila['Frecuencia_Compras']:.1f} pedidos acumulados en promedio; "
            f"última compra hace {fila['Recencia_Dias']:.1f} días; "
            f"gasto acumulado medio de USD {fila['Gasto_Total_USD']:,.0f}.").replace("Compra cada perfil: ", "")
