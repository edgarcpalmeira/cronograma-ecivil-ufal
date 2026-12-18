# Gera index.html a partir de template.html + data.json + meta.json (evita colar o JSON na mão).
import json, pathlib
d = pathlib.Path(__file__).parent
data = json.loads((d / "data.json").read_text(encoding="utf-8"))
meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
html = (d / "template.html").read_text(encoding="utf-8")
html = html.replace("/*DATA*/[]", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
html = html.replace("{{N}}", str(len(data))).replace("{{DATA}}", meta["atualizado"])
(d / "index.html").write_text(html, encoding="utf-8")
print("ok", len(data), "turmas, atualizado em", meta["atualizado"])
