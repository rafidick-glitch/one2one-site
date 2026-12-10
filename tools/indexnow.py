"""Send the pages changed in the last push to IndexNow (Bing, Yandex, Seznam...).
Run by .github/workflows/indexnow.yml. Manual run (MANUAL=true) sends every page in the sitemap."""
import json, os, re, subprocess, urllib.error, urllib.request

HOST = "one2onecaregiver.com"
KEY = "8fdc05c42d52084a67537fb0be500cd2"  # public key; the same value is in public/<KEY>.txt

sitemap = set(re.findall(r"<loc>([^<]+)</loc>", open("public/sitemap.xml", encoding="utf-8").read()))

def url_for(path):
    p = path[len("public/"):]
    if p.endswith("index.html"):
        p = p[: -len("index.html")]
    elif p.endswith(".html"):
        p = p[: -len(".html")]
    return f"https://{HOST}/{p}"

if os.environ.get("MANUAL") == "true":
    urls = sorted(sitemap)
else:
    before, after = os.environ.get("BEFORE", ""), os.environ["AFTER"]
    rng = [after + "~1", after] if not before or set(before) == {"0"} else [before, after]
    out = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AM", *rng, "--", "public"],
                         capture_output=True, text=True, check=True).stdout.split()
    urls = sorted({url_for(f) for f in out if f.endswith(".html")} & sitemap)

key_url = f"https://{HOST}/{KEY}.txt"
try:
    with urllib.request.urlopen(key_url, timeout=30) as r:
        print("key file:", r.status, r.read()[:40])
except Exception as e:
    print("key file not reachable:", e)

print(f"{len(urls)} page(s) to send")
for i in range(0, len(urls), 10000):
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt",
                       "urlList": urls[i:i + 10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print("IndexNow answered", r.status)
    except urllib.error.HTTPError as e:
        print("IndexNow answered", e.code, e.read()[:500])
        raise
