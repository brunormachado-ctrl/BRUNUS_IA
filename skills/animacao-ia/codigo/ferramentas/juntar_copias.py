# Junta o trabalho de varios agentes, cada um numa copia propria do projeto, de volta no projeto principal.
# Cada papel e dono de certos arquivos; so esses arquivos voltam. Antes de juntar, faz um backup de src/.
# Estrutura esperada: copias/<papel>/src/... (uma copia de src/ por papel, criada com: cp -R src copias/<papel>/src)
# Uso (na pasta do projeto): python ferramentas/juntar_copias.py <historia> [camera,mundo,materiais,bonecos,acabamento]
import filecmp, glob, os, shutil, sys, time

hist = sys.argv[1] if len(sys.argv) > 1 else sys.exit("informe a historia, ex.: python ferramentas/juntar_copias.py pisa")
V = f"videos/{hist}"
DONOS = {
    "camera": [f"{V}/story.ts", f"{V}/scene.ts"],
    "mundo": [f"{V}/world.ts", "motor/lights.ts", "motor/shade.ts", "motor/grade.ts"],
    "materiais": ["motor/paint.ts", f"{V}/build.ts"],
    "bonecos": ["motor/toon.ts", f"{V}/cast.ts", f"{V}/chars.ts", "motor/cardshade.ts"],
    "acabamento": ["motor/ink.ts", "motor/lensblur.ts", f"{V}/*.tsx"],
}
papeis = sys.argv[2].split(",") if len(sys.argv) > 2 else list(DONOS)
bak = os.path.join("backup", time.strftime("src_%Y%m%d_%H%M%S"))
shutil.copytree("src", bak)
print("backup ->", bak)
for p in papeis:
    base = os.path.join("copias", p, "src")
    if not os.path.isdir(base):
        print(f"  {p}: sem copia em {base} (pulado)"); continue
    for padrao in DONOS[p]:
        achados = glob.glob(os.path.join(base, padrao))
        for a in achados:
            rel = os.path.relpath(a, base); b = os.path.join("src", rel)
            if os.path.exists(b) and filecmp.cmp(a, b, shallow=False):
                print(f"  {p}: {rel} sem mudanca"); continue
            os.makedirs(os.path.dirname(b), exist_ok=True); shutil.copy2(a, b)
            print(f"  {p}: {rel} -> projeto")
print("Agora rode: npx tsc   (e depois copie o src/ juntado de volta para cada copia antes da proxima rodada)")
