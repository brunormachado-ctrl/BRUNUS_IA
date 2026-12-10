# Gera o cenas.json usado por conferir_video.py a partir do story.ts / scene.ts de uma historia.
# Le a lista SHOTS ({ id, a, b }), as fusoes XFADE, o FLASH_AT e os cortes { f: N, cut: true } quando existem.
# Uso: python ferramentas/cenas_json.py src/videos/<historia>/story.ts out/<historia>/cenas.json [--flash 86,350]
#   --flash informa quadros de flash que o arquivo calcula em codigo (ex.: FLASHES do modo 3D).
import json, os, re, sys

args = sys.argv[1:]
flash_extra = []
if "--flash" in args:
    i = args.index("--flash"); flash_extra = [int(x) for x in args[i + 1].split(",") if x]; del args[i:i + 2]
src_path = args[0] if args else "src/videos/pisa/story.ts"
out_path = args[1] if len(args) > 1 else "out/cenas.json"
src = open(src_path, encoding="utf-8").read()
total = re.search(r"TOTAL = (?:Math\.round\()?([\d.]+)(?: \* (\d+)\))?", src)
total_f = int(round(float(total.group(1)) * (int(total.group(2)) if total and total.group(2) else 1))) if total else None
shots = []
for i, a, b in re.findall(r"\{ id: (\d+), a: (\d+), b: (\w+)", src):
    shots.append({"id": int(i), "a": int(a), "b": int(b) if b.isdigit() else total_f})
xf = {}
m = re.search(r"XFADE[^=]*= \{([^}]*)\}", src)
if m:
    xf = {int(k): int(v) for k, v in re.findall(r"(\d+): (\d+)", m.group(1))}
xfade = [[s["a"] - xf[s["id"]] // 2, s["a"] + xf[s["id"]] // 2] for s in shots if s["id"] in xf]
cuts = [[int(f), int(f)] for f in re.findall(r"\{ f: (\d+), cut: true", src)]
flashes = [int(f) for f in re.findall(r"FLASH_AT = (\d+)", src)] + flash_extra
out = {"shots": shots, "xfade": xfade, "planned": cuts + [[f, f + 4] for f in flashes[1:]]}
if flashes:
    out["flash"] = [flashes[0], flashes[0] + 4]
os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
json.dump(out, open(out_path, "w"), indent=1)
print(len(shots), "cenas | fusoes", xfade, "| flashes", flashes, "| cortes", [c[0] for c in cuts], "->", out_path)
