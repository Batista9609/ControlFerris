import json
from datetime import datetime

def detectar():
    trenes = json.load(open("data/trains.json"))
    alertas = []
    por_linea = {}

    for t in trenes:
        retraso = t.get("delayMinutes", 0) or 0
        linea = t.get("line", "?")
        if retraso >= 20:
            alertas.append({
                "tren": t.get("id"),
                "linea": linea,
                "severidad": "alta",
                "retraso": retraso,
                "motivo": "retraso de " + str(retraso) + " min",
            })
        elif retraso >= 10:
            alertas.append({
                "tren": t.get("id"),
                "linea": linea,
                "severidad": "media",
                "retraso": retraso,
                "motivo": "retraso de " + str(retraso) + " min",
            })
        # para la propagacion
        if retraso >= 10:
            if linea not in por_linea:
                por_linea[linea] = []
            por_linea[linea].append(t.get("id"))

    # propagacion: 2 o mas trenes de la misma linea
    for linea, ids in por_linea.items():
        if len(ids) >= 2:
            alertas.append({
                "tren": ",".join(ids),
                "linea": linea,
                "severidad": "alta",
                "retraso": None,
                "motivo": "propagacion en linea " + linea,
            })

    json.dump(alertas, open("data/alerts.json", "w"), indent=2)
    print("alertas:", len(alertas))
    return alertas

if __name__ == "__main__":
    detectar()
