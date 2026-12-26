"""Netlify build step: copy the live Roby Stays site and point its links at the new address."""
import os, re, urllib.request

OLD = "https://roby-stays.vercel.app"
NEW = os.environ.get("URL", OLD).rstrip("/")
queue = ["index.html", "near-jkia.html", "long-stays.html", "fedha-guide.html", "faq.html",
         "style.css", "config.js", "robots.txt", "sitemap.xml"]
seen = set()
while queue:
    path = queue.pop(0)
    if path in seen:
        continue
    seen.add(path)
    data = urllib.request.urlopen(OLD + "/" + path, timeout=60).read()
    if path.endswith((".html", ".css", ".js", ".txt", ".xml")):
        text = data.decode("utf-8")
        queue += re.findall(r"images/[\w.-]+\.(?:jpg|jpeg|png|svg|webp|ico)", text)
        data = text.replace(OLD, NEW).encode("utf-8")
    target = os.path.join("out", path)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as f:
        f.write(data)
print("copied", len(seen), "files; address is now", NEW)
