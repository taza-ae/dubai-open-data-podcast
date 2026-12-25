#!/usr/bin/env python3
"""Draws the square podcast cover, cover-3000x3000.jpg: lettering by headless Chrome over the octopus picture.
Usage: cover.py <octopus.png with transparent background> <wordmark.png>   (needs Pillow and Google Chrome)"""
import os, subprocess, sys, tempfile, shutil
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
art, mark = (os.path.abspath(p) for p in sys.argv[1:3])
t = tempfile.mkdtemp()
i = Image.open(art).convert("RGBA"); i = i.crop(i.getchannel("A").point(lambda a: 255 if a > 12 else 0).getbbox()); i.save(t + "/o.png")
html = f"""<!doctype html><meta charset=utf-8><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1500px;height:1500px;overflow:hidden}}
body{{position:relative;font-family:"Helvetica Neue",Helvetica,sans-serif;color:#fff;background:linear-gradient(180deg,rgb(16,42,82),rgb(9,74,104))}}
.g{{position:absolute;left:150px;bottom:20px;width:1200px;height:800px;border-radius:50%;background:radial-gradient(closest-side,rgba(77,187,157,.34),rgba(77,187,157,0))}}
.o{{position:absolute;left:50%;transform:translateX(-50%);bottom:70px;width:1240px}}
.z{{position:absolute;left:110px;top:104px;right:110px}}
.m{{height:104px;display:block}}
.k{{margin-top:50px;font-size:40px;font-weight:700;letter-spacing:.07em;color:#7fd6c2}}
h1{{margin-top:14px;font-size:150px;line-height:1.02;font-weight:700;letter-spacing:-.015em}}
</style><div class=g></div><img class=o src="file://{t}/o.png"><div class=z><img class=m src="file://{mark}"><div class=k>AUDIO BRIEFINGS &nbsp;·&nbsp; WITH TRANSCRIPTS</div><h1>Dubai open data<br>briefings</h1></div>"""
open(t + "/a.html", "w").write(html)
try:
    subprocess.run([CH, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2", "--user-data-dir=" + t + "/p", "--no-first-run",
                    "--allow-file-access-from-files", "--window-size=1500,1500", "--screenshot=" + t + "/a.png", "file://" + t + "/a.html"], capture_output=True, timeout=60)
except subprocess.TimeoutExpired:
    pass
im = Image.open(t + "/a.png").convert("RGB")
assert im.size == (3000, 3000), im.size
out = os.path.join(ROOT, "cover-3000x3000.jpg")
im.save(out, quality=84, optimize=True, progressive=True)
print(out, os.path.getsize(out) // 1024, "KB")
shutil.rmtree(t, ignore_errors=True)
