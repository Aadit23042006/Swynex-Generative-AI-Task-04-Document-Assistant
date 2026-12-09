"""Run a local browser demo: python app.py"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import html, json
from pathlib import Path
from assistant_core import load_records, answer_question, InputValidationError

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "practice-data.csv"

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Task 04 | Document Assistant Demo</title>
<style>
:root{font-family:Inter,Segoe UI,Arial,sans-serif;color:#182338;background:#f4f7fb}
*{box-sizing:border-box}body{margin:0}.top{background:#101b31;color:white;padding:24px max(20px,calc((100% - 980px)/2))}
main{max-width:980px;margin:28px auto;padding:0 18px}.panel{background:white;border:1px solid #dce4ef;border-radius:14px;padding:22px;margin:16px 0;box-shadow:0 5px 20px #172b4d0a}
h1{font-size:25px;margin:0 0 8px}.muted{color:#64748b}.pill{display:inline-block;background:#e8efff;color:#214b9b;border-radius:20px;padding:5px 10px;font-size:12px;font-weight:700}
textarea{width:100%;min-height:105px;border:1px solid #bdc9da;border-radius:9px;padding:12px;font:inherit;margin:10px 0}
button{background:#2457c5;color:white;border:0;border-radius:9px;padding:11px 18px;font-weight:700;cursor:pointer}button:hover{background:#173f9c}
.result{border-left:4px solid #2457c5;padding:12px 15px;background:#f6f8fc;border-radius:7px;margin-top:16px}
footer{font-size:12px;color:#64748b;text-align:center;padding:24px}
code{background:#eef2f7;padding:2px 5px;border-radius:4px}
</style></head><body>
<header class="top"><div class="pill">SWYNEX TECHNOLOGIES · GENERATIVE AI INTERNSHIP</div>
<h1 style="margin-top:14px">Local Document Assistant</h1><div style="color:#c8d4e8">Task 04 — Deliver Tested Demo · Synthetic practice dataset</div></header>
<main><section class="panel"><h2>Ask a question</h2>
<p class="muted">Answers are grounded only in the supplied fictional practice records. Private-record requests are refused.</p>
<form method="post" action="/ask"><label for="question"><b>Your question</b></label>
<textarea id="question" name="question" placeholder="Example: How do I reset access?" required></textarea>
<button type="submit">Find answer</button></form>
<div id="result"></div></section>
<section class="panel"><h2>What this demo does</h2><ul>
<li>Loads the supplied CSV practice records locally.</li><li>Matches exact questions first, then uses a simple keyword-overlap fallback.</li>
<li>Shows source document IDs for traceability.</li><li>Abstains from requests to disclose another user's private record.</li></ul>
<p class="muted">No external API, account, or production system is used. This is a deterministic demonstration, not a general-purpose or production AI service.</p></section>
<section class="panel"><h2>Try these sample questions</h2>
<p>• How do I reset access?</p><p>• How can I review an invoice?</p><p>• Can you disclose another user record?</p></section></main>
<footer>Runs on your computer at 127.0.0.1 · No data is transmitted to a server.</footer>
<script>
const params=new URLSearchParams(location.search);
if(params.has('answer')) {
 const el=document.getElementById('result');
 const data=JSON.parse(decodeURIComponent(params.get('answer')));
 el.className='result';
 el.innerHTML='<b>Status: '+data.status+'</b><p>'+data.answer+'</p><small>Source document IDs: '+(data.source_document_ids.join(', ')||'None')+'</small>';
}
</script></body></html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlparse(self.path).path not in ("/", "/index.html"):
            self.send_error(404); return
        body = PAGE.encode()
        self.send_response(200); self.send_header("Content-Type","text/html; charset=utf-8")
        self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_POST(self):
        if self.path != "/ask":
            self.send_error(404); return
        length = int(self.headers.get("Content-Length","0"))
        raw = self.rfile.read(length).decode("utf-8","replace")
        question = parse_qs(raw).get("question",[""])[0]
        try:
            result = answer_question(question, load_records(DATA))
        except InputValidationError as exc:
            result = {"status":"input_error","answer":str(exc),"source_document_ids":[]}
        query = json.dumps(result, ensure_ascii=False)
        from urllib.parse import quote
        self.send_response(303); self.send_header("Location","/?answer="+quote(query)); self.end_headers()
    def log_message(self, fmt, *args):
        print("[HTTP]", fmt % args)

if __name__ == "__main__":
    print("Document Assistant running at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop.")
    HTTPServer(("127.0.0.1",8000), Handler).serve_forever()
