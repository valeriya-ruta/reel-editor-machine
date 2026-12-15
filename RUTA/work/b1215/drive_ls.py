#!/usr/bin/env python3
"""List a link-shared Google Drive folder (no login). Usage: drive_ls.py FOLDER_ID [depth]
Prints: kind<TAB>id<TAB>path. Download a file: curl -sL -o out "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t" """
import re, sys, urllib.request, html
def ls(fid):
    h = urllib.request.urlopen(f"https://drive.google.com/embeddedfolderview?id={fid}").read().decode()
    for m in re.finditer(r'href="https://drive\.google\.com/(drive/folders|file/d)/([\w-]+)[^"]*".*?flip-entry-title">([^<]*)', h, re.S):
        yield ("dir" if m[1].startswith("drive") else "file"), m[2], html.unescape(m[3])
def walk(fid, depth, pre=""):
    for k, i, n in ls(fid):
        print(f"{k}\t{i}\t{pre}{n}")
        if k == "dir" and depth > 0: walk(i, depth - 1, pre + n + "/")
walk(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
