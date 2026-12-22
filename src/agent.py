import json
import os
import time
from openai import OpenAI

client = OpenAI(api_key=os.getenv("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"))
modelo = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

PALABRAS = ["tren", "retraso", "incidencia", "linea", "estacion",
            "protocolo", "alerta", "ave", "renfe", "cercanias", "demora"]

def metricas(sumar_error=False):
    # lee, suma, guarda. asi de simple
    try:
        m = json.load(open("data/metrics.json"))
    except:
        m = {"peticiones": 0, "errores": 0, "latencia": 0}
    m["peticiones"] += 1
    if sumar_error:
        m["errores"] += 1
    json.dump(m, open("data/metrics.json", "w"))
    return m

def ver_trenes():
    return json.load(open("data/trains.json"))

def ver_alertas():
    return json.load(open("data/alerts.json"))

def buscar_docs(q):
    try:
        from rag import buscar
        return buscar(q)
    except Exception as e:
        print("rag fallo:", e)
        return []

def elegir_herramienta(q):
    # prompt sencillo, sin function calling
    prompt = 'Pregunta: "' + q + '"\nElige: trains, alerts o rag. Solo una palabra.'
    r = client.chat.completions.create(
        model=modelo,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
    )
    return r.choices[0].message.content.strip().lower()

def responder(pregunta):
    t0 = time.time()
    q = pregunta.lower()

    # guardrail 1: dominio
    ok = False
    for p in PALABRAS:
        if p in q:
            ok = True
            break
    if not ok:
        metricas()
        return {"respuesta": "Fuera de alcance, solo hablo de la red ferroviaria.", "fuentes": []}

    # elegir herramienta
    try:
        h = elegir_herramienta(pregunta)
    except Exception as e:
        print("llm fallo, uso heuristica:", e)
        h = "rag" if "protocolo" in q else ("alerts" if "alerta" in q else "trains")

    if "alert" in h:
        datos = ver_alertas()
        fuentes = ["data/alerts.json"]
    elif "rag" in h:
        datos = buscar_docs(pregunta)
        fuentes = ["docs/"]
    else:
        datos = ver_trenes()
        fuentes = ["data/trains.json"]

    # guardrail 2: sin datos
    if not datos:
        metricas()
        return {"respuesta": "No tengo datos para eso.", "fuentes": []}

    # respuesta con llm
    resumen = json.dumps(datos)[:1200]
    try:
        r = client.chat.completions.create(
            model=modelo,
            messages=[
                {"role": "system", "content": "Eres del centro de control. Responde en espanol con los datos dados, no inventes."},
                {"role": "user", "content": "Datos: " + resumen + "\nPregunta: " + pregunta},
            ],
            temperature=0,
        )
        texto = r.choices[0].message.content
    except Exception as e:
        texto = "No pude consultar el modelo. Datos: " + resumen[:300]

    metricas()
    # guardrail 3: fuentes siempre
    return {"respuesta": texto, "fuentes": fuentes}
