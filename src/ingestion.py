import json
import random
import requests
from datetime import datetime

URL = "https://radardetrenes.com/api/v1/fleet?type=all"


def bajar_trenes():
    try:
        r = requests.get(URL, timeout=10)
        datos = r.json()
        if isinstance(datos, list):
            trenes = datos
        else:
            trenes = datos.get("trains", [])
        print("trenes de la api:", len(trenes))
    except Exception as e:
        print("fallo la api, tiro de simulados:", e)
        trenes = []
        lineas = ["AVE", "Avlo", "Alvia", "Regional", "Media Distancia"]
        for i in range(12):
            trenes.append({
                "id": "SIM-" + str(i),
                "line": random.choice(lineas),
                "latitude": round(random.uniform(36, 43), 3),
                "longitude": round(random.uniform(-9, 3), 3),
                "delayMinutes": random.choice([0, 0, 5, 12, 18, 25, 40]),
                "origin": "Madrid",
                "destination": "Barcelona",
            })

    with open("data/trains.json", "w") as f:
        json.dump(trenes, f, indent=2)
    return trenes


if __name__ == "__main__":
    bajar_trenes()
