import shutil, sys, datetime

p = "index.html"
s = open(p, encoding="utf-8").read()
bak = p + ".bak-" + datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
shutil.copy(p, bak)

if "badge.js" in s:
    print("El badge ya estaba puesto."); sys.exit(0)

snippet = (
    '\n<!-- Would You Come Back(TM) verified score badge -->\n'
    '<script src="https://vote-uploader-248486933068.us-central1.run.app'
    '/badge.js?id=dwings-ribs&pos=top-right&top=90"></script>\n'
)

if s.count("</body>") != 1:
    print("No encontre un unico </body>"); sys.exit(1)

s = s.replace("</body>", snippet + "</body>", 1)
open(p, "w", encoding="utf-8").write(s)
print("OK: badge insertado. Respaldo:", bak)
