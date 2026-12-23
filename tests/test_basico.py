import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


def test_detection_genera_alerta_alta():
    from detection import detectar
    datos = [{"id": "T1", "line": "AVE", "delayMinutes": 25}]
    os.makedirs("data", exist_ok=True)
    with open("data/trains.json", "w") as f:
        json.dump(datos, f)
    alertas = detectar()
    assert any(a["severidad"] == "alta" for a in alertas)


def test_guardrail_fuera_dominio():
    from agent import responder
    r = responder("quien gano el mundial de futbol")
    assert "Fuera de alcance" in r["respuesta"]


def test_rag_devuelve_algo():
    from rag import buscar
    res = buscar("retraso de 25 minutos")
    assert len(res) > 0
