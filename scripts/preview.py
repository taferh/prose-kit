#!/usr/bin/env python3
"""HTML preview of a piece: title, sections in outline order with their figures, and
references. Each block carries a label (05.2 = section 05, block 2) for comments by
reference; labels and the section notes are not part of the text. The section files
stay the source of the text.

Usage:
  python3 scripts/preview.py pieces/<slug>                  -> build/<slug>.html (read-only)
  python3 scripts/preview.py pieces/<slug> --serve [PORT]   -> editable page on http://127.0.0.1:PORT/

In --serve mode, double-click a block (or click its label) to edit its markdown.
Save writes only that block back to sections/<id>.md (an empty block deletes it; a
blank line splits it in two), runs scripts/check.py on the section and reloads the
page. A block that changed on disk since the page loaded is not overwritten.
"""
import html
import json
import re
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check import parse_outline, words  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BLOCK_SPLIT = r"\n\s*\n"


def inline(text: str) -> str:
    t = html.escape(text, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"(https?://[^\s<]+[^\s<.,;)])", r'<a href="\1">\1</a>', t)
    return t


def block_html(block: str, img_dir: str) -> tuple[str, str]:
    """(kind, html) for one markdown block."""
    m = re.match(r"^!\[(.*?)\]\((.+?)\)$", block.strip())
    if m:
        alt, src = m.groups()
        src = src if src.startswith("http") else f"{img_dir}/{src}"
        return "figure", f'<figure><img src="{html.escape(src)}" alt="{html.escape(alt)}"><figcaption>{inline(alt)}</figcaption></figure>'
    lines = block.strip().split("\n")
    if all(re.match(r"^[-*] ", l) for l in lines):
        return "list", "<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>"
    if all(re.match(r"^\d+\. ", l) for l in lines):
        return "list", "<ol>" + "".join(f"<li>{inline(re.sub(r'^\d+\. ', '', l))}</li>" for l in lines) + "</ol>"
    return "p", f"<p>{inline(' '.join(lines))}</p>"


def spans(text: str) -> list[tuple[int, int]]:
    """(start, end) of each non-empty block, without its outer whitespace."""
    out, pos = [], 0
    for m in list(re.finditer(BLOCK_SPLIT, text)) + [None]:
        end = m.start() if m else len(text)
        seg = text[pos:end]
        if seg.strip():
            out.append((pos + len(seg) - len(seg.lstrip()), end - len(seg) + len(seg.rstrip())))
        if m:
            pos = m.end()
    return out


def blocks(path: Path) -> list[str]:
    text = path.read_text()
    return [text[a:b] for a, b in spans(text)]


def build(piece: Path, img_dir: str, editable: bool) -> str:
    _, items = parse_outline((piece / "outline.md").read_text())
    brief = (piece / "brief.md").read_text()
    m = re.search(r"^#\s+Brief:\s*(.+)$", brief, re.M)
    title = m.group(1).strip() if m else piece.name
    body, total, raw = [], 0, {}
    for it in items:
        sid = it["id"]
        num = sid.split("-")[0]
        p = piece / "sections" / f"{sid}.md"
        if not p.exists():
            body.append(f'<section><div class="note">{num} · {html.escape(sid)} · missing</div></section>')
            continue
        bl = blocks(p)
        raw[sid] = bl
        n = words(p.read_text())
        total += n
        budget = it.get("words")
        parts = [f'<section id="s{num}"><div class="note">{num} · {html.escape(sid)} · {n} words'
                 + (f" / {budget}" if budget else "") + "</div>"]
        k = 0
        for i, block in enumerate(bl):
            attrs = f'data-sec="{html.escape(sid)}" data-idx="{i}"'
            if block.startswith("## "):
                parts.append(f'<h2 class="ed" {attrs}><span class="lab">{num}</span>{inline(block[3:].strip())}</h2>')
                continue
            k += 1
            kind, h = block_html(block, img_dir)
            parts.append(f'<div class="blk ed {kind}" {attrs}><span class="lab">{num}.{k}</span>{h}</div>')
        parts.append("</section>")
        body.append("\n".join(parts))
    refs = piece / "references.md"
    if refs.exists() and refs.read_text().strip():
        lines = [l for l in refs.read_text().strip().split("\n") if l.strip()]
        body.append('<section id="refs"><h2>References</h2><ol class="refs">'
                    + "".join(f"<li>{inline(re.sub(r'^\d+\. ', '', l))}</li>" for l in lines) + "</ol></section>")
    hint = ("double-click a block, or click its label, to edit it" if editable
            else "labels in the margin are for comments only")
    script = ""
    if editable:
        data = json.dumps(raw).replace("</", "<\\/")
        script = f"<script>const RAW = {data};</script><script>{EDITOR_JS}</script>"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{CSS}</style></head><body><main>
<h1>{html.escape(title)}</h1>
<div class="meta">Preview of pieces/{html.escape(piece.name)} · {total} words in the sections · {hint}</div>
{chr(10).join(body)}
</main><div id="status"></div>{script}</body></html>
"""


CSS = """
body { font: 18px/1.6 Georgia, 'Times New Roman', serif; color: #1d1d1f; background: #fafaf8; margin: 0; }
main { max-width: 720px; margin: 0 auto; padding: 48px 24px 120px 96px; }
h1 { font-size: 34px; line-height: 1.2; margin: 0 0 8px; }
.meta { font: 13px system-ui, sans-serif; color: #888; margin-bottom: 40px; }
h2 { font-size: 24px; line-height: 1.3; margin: 48px 0 12px; position: relative; }
section { position: relative; }
.note { font: 12px system-ui, sans-serif; color: #999; margin-top: 40px; border-top: 1px solid #e5e5e0; padding-top: 8px; }
.blk { position: relative; }
.lab { position: absolute; left: -72px; width: 60px; text-align: right; font: 12px/2.2 system-ui, sans-serif; color: #b0b0a8; user-select: none; }
h2 .lab { line-height: 1.6; }
p { margin: 0 0 16px; } ul, ol { margin: 0 0 16px; padding-left: 24px; }
figure { margin: 24px 0; } img { max-width: 100%; border: 1px solid #e5e5e0; }
figcaption { font: 14px system-ui, sans-serif; color: #666; margin-top: 6px; }
.refs { font-size: 15px; } a { color: #1a5fb4; word-break: break-all; }
code { font-size: 15px; }
.ed:hover { background: #f1f0ea; } .ed .lab { cursor: pointer; }
.editor textarea { width: 100%; box-sizing: border-box; font: 15px/1.5 ui-monospace, monospace; padding: 10px; border: 1px solid #9a9a90; border-radius: 4px; background: #fff; }
.editor .bar { font: 13px system-ui, sans-serif; margin: 6px 0 18px; display: flex; gap: 8px; align-items: center; color: #777; }
.editor button { font: 13px system-ui, sans-serif; padding: 4px 12px; border: 1px solid #9a9a90; border-radius: 4px; background: #fff; cursor: pointer; }
.editor button.save { background: #1d1d1f; color: #fff; border-color: #1d1d1f; }
#status { position: fixed; bottom: 0; left: 0; right: 0; font: 13px/1.4 ui-monospace, monospace; background: #1d1d1f; color: #eee; padding: 6px 12px; white-space: pre-wrap; max-height: 40vh; overflow: auto; display: none; }
"""

EDITOR_JS = r"""
const status = document.getElementById('status');
function show(msg) { if (!msg) { status.style.display = 'none'; return; } status.textContent = msg; status.style.display = 'block'; }
const last = sessionStorage.getItem('preview-status'); if (last) { show(last); sessionStorage.removeItem('preview-status'); }
const y = sessionStorage.getItem('preview-scroll'); if (y) { window.scrollTo(0, +y); sessionStorage.removeItem('preview-scroll'); }
let open = null;
function edit(el) {
  if (open) return;
  const sec = el.dataset.sec, idx = +el.dataset.idx, orig = RAW[sec][idx];
  const box = document.createElement('div'); box.className = 'editor';
  const ta = document.createElement('textarea'); ta.value = orig;
  const bar = document.createElement('div'); bar.className = 'bar';
  const save = document.createElement('button'); save.textContent = 'Save'; save.className = 'save';
  const cancel = document.createElement('button'); cancel.textContent = 'Cancel';
  const tip = document.createElement('span'); tip.textContent = 'Ctrl+Enter saves, Esc cancels. Empty deletes the block; a blank line splits it.';
  bar.append(save, cancel, tip); box.append(ta, bar);
  el.style.display = 'none'; el.after(box); open = box;
  const fit = () => { ta.style.height = 'auto'; ta.style.height = (ta.scrollHeight + 4) + 'px'; };
  ta.addEventListener('input', fit); fit(); ta.focus();
  const close = () => { box.remove(); el.style.display = ''; open = null; };
  cancel.onclick = close;
  save.onclick = async () => {
    if (ta.value === orig) { close(); return; }
    save.disabled = true; show('Saving ' + sec + ' and running the check…');
    try {
      const r = await fetch('/save', { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ sec, idx, orig, text: ta.value }) });
      const j = await r.json();
      if (!r.ok) { show('Not saved: ' + j.error); save.disabled = false; return; }
      sessionStorage.setItem('preview-status', 'Saved ' + sec + '\n' + j.check);
      sessionStorage.setItem('preview-scroll', String(window.scrollY));
      location.reload();
    } catch (e) { show('Not saved: ' + e); save.disabled = false; }
  };
  ta.addEventListener('keydown', e => {
    if (e.key === 'Escape') close();
    if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) save.onclick();
  });
}
document.querySelectorAll('.ed').forEach(el => {
  el.addEventListener('dblclick', e => { if (!e.target.closest('a')) edit(el); });
  el.querySelector('.lab').addEventListener('click', () => edit(el));
});
status.addEventListener('click', () => show(''));
"""


def save_block(piece: Path, sec: str, idx: int, orig: str, text: str) -> tuple[int, dict]:
    _, items = parse_outline((piece / "outline.md").read_text())
    if sec not in {it["id"] for it in items}:
        return 400, {"error": f"unknown section {sec}"}
    path = piece / "sections" / f"{sec}.md"
    old = path.read_text()
    sp = spans(old)
    if not (0 <= idx < len(sp)) or old[sp[idx][0]:sp[idx][1]] != orig:
        return 409, {"error": "this block changed on disk since the page loaded; reload the page and edit again"}
    a, b = sp[idx]
    new = "\n\n".join(x.strip() for x in re.split(BLOCK_SPLIT, text.strip()) if x.strip())
    if not new:  # delete the block and one separator next to it
        if idx + 1 < len(sp):
            b = sp[idx + 1][0]
        elif idx > 0:
            a = sp[idx - 1][1]
    path.write_text(old[:a] + new + old[b:])  # every other byte stays as it was
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check.py"), str(piece), "--section", sec],
                       cwd=ROOT, capture_output=True, text=True, timeout=120)
    lines = [l for l in (r.stdout + r.stderr).splitlines() if l.strip()]
    return 200, {"check": "\n".join(lines[-12:])}


def serve(piece: Path, port: int) -> None:
    class Handler(BaseHTTPRequestHandler):
        def _send(self, code: int, body: bytes, ctype: str) -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            path = self.path.split("?")[0]
            if path in ("/", "/index.html"):
                return self._send(200, build(piece, "", True).encode(), "text/html; charset=utf-8")
            f = (piece / path.lstrip("/")).resolve()
            if path.startswith("/img/") and f.is_file() and (piece / "img") in f.parents:
                ctype = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".svg": "image/svg+xml"}.get(f.suffix, "application/octet-stream")
                return self._send(200, f.read_bytes(), ctype)
            self._send(404, b"not found", "text/plain")

        def do_POST(self):
            if self.path != "/save":
                return self._send(404, b"not found", "text/plain")
            try:
                d = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
                code, out = save_block(piece, str(d["sec"]), int(d["idx"]), str(d["orig"]), str(d["text"]))
            except Exception as e:  # report, never crash the server
                code, out = 500, {"error": str(e)}
            self._send(code, json.dumps(out).encode(), "application/json")

        def log_message(self, fmt, *args):
            if self.command == "POST":
                sys.stderr.write("%s\n" % (fmt % args))

    srv = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print(f"editing pieces/{piece.name} on http://127.0.0.1:{port}/  (Ctrl+C to stop)", flush=True)
    srv.serve_forever()


def main() -> int:
    piece = Path(sys.argv[1]).resolve()
    if "--serve" in sys.argv:
        i = sys.argv.index("--serve")
        port = int(sys.argv[i + 1]) if len(sys.argv) > i + 1 else 8765
        serve(piece, port)
        return 0
    out = ROOT / "build" / f"{piece.name}.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(build(piece, "../" + str(piece.relative_to(ROOT)), False))
    print(out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
