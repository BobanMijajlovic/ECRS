"""List clickable elements under the minimum touch size in canvas .dc.html files.

Usage: python3 scan_touch.py [--min 48] [--size sm] FILE...
Checks <button>, <a href>, <input>, <select>, <label> and anything with onClick.
Heights written as {{z.key}} are resolved from the size table `sm: { key: 'NNpx' }`.
"""
import re, sys

def tokens(src, size):
    m = re.search(r"\b%s:\s*\{([^}]*)\}" % size, src)
    return dict(re.findall(r"(\w+):\s*'(\d+)px'", m.group(1))) if m else {}

def px(val, tok):
    val = val.strip()
    m = re.fullmatch(r"(\d+)px", val)
    if m: return int(m.group(1))
    m = re.fullmatch(r"\{\{\s*z\.(\w+)\s*\}\}", val)
    if m and m.group(1) in tok: return int(tok[m.group(1)])
    return None

def scan(path, minimum, size):
    src = open(path, encoding="utf-8").read()
    tok = tokens(src, size)
    out = []
    for m in re.finditer(r"<(button|a|input|select|label|div|span|td)\b([^>]*)>", src):
        tag, attrs = m.groups()
        if 'type="hidden"' in attrs or 'type="radio"' in attrs and tag == 'input':
            continue
        if tag == 'input' and 'type="checkbox"' in attrs:
            continue  # judged by its <label> row
        click = tag in ("button", "input", "select") or "onClick" in attrs or (tag == "a" and "href" in attrs) \
            or (tag == "label" and "cursor: pointer" in attrs) or (tag == "label" and 'type="checkbox"' in src[m.end():m.end() + 200])
        if not click:
            continue
        st = re.search(r'style="([^"]*)"', attrs)
        st = st.group(1) if st else ""
        if tag == "input" and "border: 0" in st:
            # a borderless field inside a bordered <label>: the label is what the finger hits
            back = src.rfind("<label", 0, m.start())
            wrap = re.match(r'<label\b[^>]*style="([^"]*)"', src[back:]) if back >= 0 else None
            if wrap:
                st = wrap.group(1)
        hs = [px(v, tok) for v in re.findall(r"(?<![-\w])(?:min-)?height:\s*([^;]+)", st)]
        hs = [h for h in hs if h is not None]
        if hs and max(hs) < minimum:
            line = src.count("\n", 0, m.start()) + 1
            text = re.sub(r"<[^>]+>|\s+", " ", src[m.end():m.end() + 160]).strip()[:40]
            out.append(f"{path}:{line} <{tag}> {max(hs)}px  {text}")
    return out

if __name__ == "__main__":
    args, minimum, size = sys.argv[1:], 48, "sm"
    if "--min" in args: i = args.index("--min"); minimum = int(args[i + 1]); del args[i:i + 2]
    if "--size" in args: i = args.index("--size"); size = args[i + 1]; del args[i:i + 2]
    found = [l for f in args for l in scan(f, minimum, size)]
    print("\n".join(found) if found else f"OK: nothing under {minimum}px")
    sys.exit(1 if found else 0)
