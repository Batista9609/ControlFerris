import json
import sys
sys.path.insert(0, "src")

def test_detection():
    # tren con retraso 25 -> alerta alta
    from detection import detectar
    # preparar datos falsos
    json.dump(
        [{"id": "T1", "line": "AVE", "delayMinutes": 25}],
        open("data/trains.json", "w")
    )
    alertas = detectar()
    assert any(a["severidad"] == "alta" for a in alertas)

def test_guardrail_fuera_dominio():
    from agent import responder
    r = responder("quien gano el mundial")
    assert "Fuera de alcance" in r["respuesta"]

def test_rag_devuelve_algo():
    from rag import buscar
    res = buscar("retraso")
    assert len(res) > 0
