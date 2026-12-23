# Centro de control ferroviario con IA agéntica

Prototipo de centro de control para la red ferroviaria española. Detecta retrasos anómalos, genera alertas priorizadas y permite preguntar en lenguaje natural tanto por el estado de la red como por los protocolos de actuación.

## Componentes

- **Datos**: `src/ingestion.py` baja trenes de RadarDeTrenes y los guarda en `data/trains.json`. Si la API falla, genera datos simulados.
- **Detección**: `src/detection.py` aplica umbrales (10 y 20 min) y detecta propagación por línea. Genera `data/alerts.json`.
- **RAG**: `src/rag.py` indexa los protocolos de `docs/` en Chroma y devuelve fragmentos con la fuente citada.
- **Agente**: `src/agent.py` con 3 herramientas y 3 guardrails (dominio, sin datos, trazabilidad).
- **UI**: `src/app.py` en Streamlit con 3 pestañas (panel, consulta, monitorización).
- **Monitorización**: `data/metrics.json` con peticiones, errores y latencias.

## Instalación

```bash
pip install -r requirements.txt
cp .env.example .env
# edita .env y pon tu OPENAI_API_KEY
