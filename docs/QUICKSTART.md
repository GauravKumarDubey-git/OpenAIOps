# OpenAIOps — prototype

A local-first, rule-based event management experiment. No AI model is integrated yet.

## Run
Use Python 3.10+:
```sh
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:8000.

Send a sample event:
```sh
curl -X POST http://127.0.0.1:8000/events -H 'Content-Type: application/json' -d '{"source":"demo","resource":"server1","signature":"high_cpu","severity":"warning"}'
```
Repeat to observe correlation. The default threshold is ten accepted events per identical key in five minutes. Resolve incidents from the dashboard.

Run tests: `python -m unittest -v`.

## Limitations
In-memory state, no authentication, no persistence, no cross-resource correlation, no external ITSM integrations. Do not expose to untrusted networks. Not production-ready.

## Roadmap
Persistence, bounded retention, authentication, integration adapters, richer correlation, optional local AI assistance.
