#!/usr/bin/env python3
"""Pull new screenshots from Ruta's Drive into this folder. Rerun whenever she uploads more.

    python3 RUTA/assets/screenshots/sync.py

Walks the Drive folders "Screenshots" and "RUTA app screenshots" (link-shared, no login),
downloads every file whose Drive id is not yet in drive-ids.tsv as NN-new-<name>.<ext>
(next free number; NN is stable, never renumber), appends it to drive-ids.tsv and prints it.
Then: look at each NEW file, rename `-new-<name>` to a short slug (update drive-ids.tsv too),
and add a row to SCREENSHOTS.md. Files deleted from Drive are reported, not removed.
"""
import html, os, re, subprocess, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))

def ls(fid):  # same as RUTA/work/b1215/drive_ls.py
    h = urllib.request.urlopen(f"https://drive.google.com/embeddedfolderview?id={fid}").read().decode()
    for m in re.finditer(r'href="https://drive\.google\.com/(drive/folders|file/d)/([\w-]+)[^"]*".*?flip-entry-title">([^<]*)', h, re.S):
        yield ("dir" if m[1].startswith("drive") else "file"), m[2], html.unescape(m[3])

FOLDERS = {"Screenshots": "1ViHtEnWoTVvmL2tTVP2c3uo6VzHI_pNu",
           "RUTA app screenshots": "1aL1xSnIDk3juqTi_jMpqLusNQS-i3U1M"}
TSV = os.path.join(HERE, "drive-ids.tsv")

def walk(fid, pre):
    for kind, i, name in ls(fid):
        if kind == "dir":
            yield from walk(i, pre + name + "/")
        else:
            yield i, pre + name

known = {}
if os.path.exists(TSV):
    for line in open(TSV, encoding="utf-8"):
        f, i, p = line.rstrip("\n").split("\t")
        known[i] = f
nums = [int(m[1]) for f in os.listdir(HERE) if (m := re.match(r"(\d+)-", f))]
nxt = max(nums, default=0) + 1
seen, new = set(), []
for top, fid in FOLDERS.items():
    for i, path in walk(fid, top + "/"):
        seen.add(i)
        if i in known:
            continue
        base, ext = os.path.splitext(os.path.basename(path))
        slug = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")[:40]
        out = f"{nxt:02d}-new-{slug}{ext.lower() or '.jpg'}"
        subprocess.run(["curl", "-sfL", "-o", os.path.join(HERE, out),
                        f"https://drive.usercontent.google.com/download?id={i}&export=download&confirm=t"], check=True)
        with open(TSV, "a", encoding="utf-8") as t:
            t.write(f"{out}\t{i}\t{path}\n")
        new.append((out, path)); nxt += 1
for out, path in new:
    print(f"NEW  {out}  <- {path}")
for i, f in known.items():
    if i not in seen:
        print(f"GONE from Drive (kept here): {f}")
print(f"{len(new)} new. Catalog each NEW file in SCREENSHOTS.md." if new else "Up to date.")
