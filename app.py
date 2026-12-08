from flask import Flask, request, jsonify
from engine import Engine
app = Flask(__name__)
engine = Engine()

@app.post("/events")
def events():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="JSON object required"), 400
    try:
        return jsonify(engine.ingest(**data))
    except (ValueError, TypeError) as exc:
        return jsonify(error=str(exc)), 400

@app.get("/incidents")
def incidents():
    return jsonify(engine.list())

@app.post("/incidents/<ident>/resolve")
def resolve(ident):
    return (jsonify(resolved=True), 200) if engine.resolve(ident) else (jsonify(error="Not found"), 404)

@app.get("/")
def dashboard():
    return """<!doctype html><meta charset=utf-8><title>OpenAIOps</title>
    <style>body{font:16px system-ui;background:#101827;color:#eee;padding:30px}article{background:#202c40;padding:16px;margin:10px;border-radius:10px}button{padding:8px}</style>
    <h1>OpenAIOps</h1><p>Local incident dashboard</p><main id="items"></main>
    <script>async function refresh(){const data=await(await fetch('/incidents')).json();const root=document.getElementById('items');root.replaceChildren();for(const i of data){const a=document.createElement('article');a.textContent=i.key.join(' / ')+' | '+i.severity+' | '+i.count+' events | '+i.status;if(i.status==='open'){const b=document.createElement('button');b.textContent='Resolve';b.onclick=async()=>{await fetch('/incidents/'+i.id+'/resolve',{method:'POST'});refresh()};a.append(b)}root.append(a)}if(!data.length)root.textContent='No incidents yet'}refresh();setInterval(refresh,5000)</script>"""
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
