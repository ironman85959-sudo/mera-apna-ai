"""Mera AI Agent: ready model + tools. Sirf Python standard library."""
import json, os, re, subprocess, sys, zipfile, html
import urllib.request, urllib.parse
from pathlib import Path

URL = os.getenv("AI_URL", "http://localhost:11434/v1").rstrip("/")
MODEL = os.getenv("AI_MODEL", "qwen3:8b")
KEY = os.getenv("AI_KEY", "")
WORK = Path("workspace").resolve()
WORK.mkdir(exist_ok=True)

def http(url, method="GET", body=None, headers=None):
    if not url.startswith(("http://", "https://")):
        raise ValueError("sirf http/https")
    req = urllib.request.Request(url, data=body.encode() if body else None, method=method,
                                 headers={"User-Agent": "Mozilla/5.0", **(headers or {})})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read(2_000_000).decode("utf-8", "replace")

def clean(t):
    t = re.sub(r"(?s)<(script|style).*?</\1>|<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t))[:6000]

def path(p):
    f = (WORK / p).resolve()
    if not f.is_relative_to(WORK):
        raise ValueError("workspace ke bahar mana hai")
    return f

def ok(msg):
    return input(f"\n[IJAZAT] {msg}\nHaan ke liye y: ").strip().lower() == "y"

def web_search(query):
    return clean(http("https://html.duckduckgo.com/html/?q=" + urllib.parse.quote(query)))

def read_web(url):
    return clean(http(url))

def api_call(url, method="GET", body="", headers=None):
    if not ok(f"API call: {method} {url}\n{headers or ''} {body}"):
        return "user ne mana kiya"
    return http(url, method, body or None, headers)[:6000]

def write_file(name, content):
    f = path(name)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")
    return f"ban gayi: {f}"

def read_file(name):
    f = path(name)
    if f.suffix == ".zip":
        with zipfile.ZipFile(f) as z:
            return "\n".join(z.namelist())
    return f.read_text(encoding="utf-8", errors="replace")[:12000]

def list_files():
    return "\n".join(str(f.relative_to(WORK)) for f in WORK.rglob("*") if f.is_file()) or "khaali"

def make_zip(zip_name, files):
    with zipfile.ZipFile(path(zip_name), "w", zipfile.ZIP_DEFLATED) as z:
        for n in files:
            z.write(path(n), n)
    return "zip ban gayi: " + zip_name

def run_python(name):
    f = path(name)
    if not ok(f"Yeh code chalana hai:\n{f.read_text(encoding='utf-8')[:3000]}"):
        return "user ne mana kiya"
    r = subprocess.run([sys.executable, str(f)], cwd=WORK, capture_output=True, text=True, timeout=60)
    return (r.stdout + r.stderr)[-4000:] or "chal gaya, koi output nahi"

def remember(fact):
    with open(Path(__file__).resolve().parent / "brain" / "memory.txt", "a", encoding="utf-8") as f:
        f.write(fact.strip() + "\n")
    return "yaad rakh liya"

TOOLS = {
    "remember": (remember, "Baat hamesha ke liye yaad rakho", ["fact"]),
    "web_search": (web_search, "Internet par search", ["query"]),
    "read_web": (read_web, "Web page padho", ["url"]),
    "api_call": (api_call, "HTTP API call", ["url", "method", "body", "headers"]),
    "write_file": (write_file, "File banao ya badlo", ["name", "content"]),
    "read_file": (read_file, "File padho, zip ki list bhi", ["name"]),
    "list_files": (list_files, "Workspace ki files", []),
    "make_zip": (make_zip, "Zip banao", ["zip_name", "files"]),
    "run_python": (run_python, "Python file chalao", ["name"]),
}
TYPES = {"headers": {"type": "object"}, "files": {"type": "array", "items": {"type": "string"}}}
SPECS = [{"type": "function", "function": {"name": n, "description": d, "parameters": {
    "type": "object", "properties": {a: TYPES.get(a, {"type": "string"}) for a in args},
    "required": [a for a in args if a not in ("method", "body", "headers")]}}}
    for n, (_, d, args) in TOOLS.items()]

BRAIN = Path(__file__).resolve().parent / "brain"
SYSTEM = ((BRAIN / "instructions.txt").read_text(encoding="utf-8")
          + "\nYaad rakhi baatein:\n" + (BRAIN / "memory.txt").read_text(encoding="utf-8"))

def ask(history):
    headers = {"Content-Type": "application/json"}
    if KEY:
        headers["Authorization"] = "Bearer " + KEY
    body = json.dumps({"model": MODEL, "messages": history, "tools": SPECS})
    return json.loads(http(URL + "/chat/completions", "POST", body, headers))["choices"][0]["message"]

def turn(history, text):
    history.append({"role": "user", "content": text})
    for _ in range(15):
        msg = ask(history)
        history.append(msg)
        if not msg.get("tool_calls"):
            return msg.get("content") or ""
        for c in msg["tool_calls"]:
            name = c["function"]["name"]
            print("  ->", name)
            try:
                args = json.loads(c["function"]["arguments"] or "{}")
                out = TOOLS[name][0](**args)
            except Exception as e:
                out = f"error: {e}"
            history.append({"role": "tool", "tool_call_id": c["id"], "content": str(out)})
    return "Bahut steps ho gaye, ruk raha hoon."

if __name__ == "__main__":
    history = [{"role": "system", "content": SYSTEM}]
    while (m := input("\nTum: ")) != "exit":
        try:
            print("AI:", turn(history, m))
        except Exception as e:
            print("Error:", e)
