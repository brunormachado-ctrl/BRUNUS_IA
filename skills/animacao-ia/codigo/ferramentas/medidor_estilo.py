"""Medidor de estilo: mede quadros do seu video e compara com os alvos do manual do estilo.

Uso:
  python ferramentas/medidor_estilo.py fotos out/<historia>/x_*.jpg [--luz dia|dourada] [--json saida.json]
  python ferramentas/medidor_estilo.py video out/<historia>/video.mp4 [--luz dia|dourada] [--json saida.json]

Fotos: mede cada imagem e a media. Video: tira 4 quadros por segundo para cor e desfoque e mede o movimento
quadro a quadro em baixa resolucao (precisa do ffmpeg). Precisa de numpy, pillow e scipy.

O que e medido (secoes do referencias/manual-do-estilo.md entre colchetes):
  brilho mediano, quase-brancos e pretos levantados [3]; areas pretas grandes e quantidade de contorno [2, 3];
  saturacao das superficies iluminadas [3]; fundo desfocado [5]; camera parada [8].
Cada item sai como OK (ideal), ~~ (aceitavel) ou !! (fora). Os numeros sao alvos, nao leis: um quadro noturno ou um close escuro pode sair do alvo de proposito.
"""
import glob, json, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

# ------------------------------------------------------------------ alvos (manual-do-estilo.md, secao 10)
# cada alvo: (ideal_min, ideal_max, aceitavel_min, aceitavel_max). "Ideal" = o que os shorts profissionais do genero
# medem; "aceitavel" = o que os exemplos desta skill ja alcancam e ainda fica bom no celular.
ALVOS = {
    "dia": {"brilho_mediano": (0.50, 0.66, 0.40, 0.75), "quase_branco_p99": (0.89, 1.0, 0.80, 1.0),
            "pretos_p5": (0.15, 0.40, 0.03, 0.50), "area_preta_grande_pct": (0.0, 1.5, 0.0, 15.0),
            "contorno_pct": (1.0, 4.0, 0.5, 6.0), "croma_iluminado_p50": (30, 999, 15, 999),
            "croma_iluminado_p90": (50, 999, 40, 999)},
    "dourada": {"brilho_mediano": (0.45, 0.62, 0.35, 0.70), "quase_branco_p99": (0.85, 1.0, 0.75, 1.0),
                "pretos_p5": (0.10, 0.40, 0.03, 0.50), "area_preta_grande_pct": (0.0, 2.0, 0.0, 15.0),
                "contorno_pct": (1.0, 4.0, 0.5, 6.0), "croma_iluminado_p50": (25, 999, 15, 999),
                "croma_iluminado_p90": (45, 999, 35, 999), "saturacao_hsv_p50": (0.0, 0.55, 0.0, 0.65)},
}
VIDEO_ALVOS = {"fundo_desfocado_pct": (20, 45, 10, 60), "maior_parada_quadros": (0, 3, 0, 8),
               "quadros_parados_pct": (0, 15, 0, 25)}
DICAS = {
    "brilho_mediano": "abaixo: suba a exposicao ou a curva do grade (motor/grade.ts); acima: abaixe a exposicao [3]",
    "quase_branco_p99": "faltam brancos: rostos e nuvens devem chegar a ~0,97 [3, 7]",
    "pretos_p5": "pretos esmagados: use escuros coloridos (marinho, berinjela, ameixa), nunca preto puro [3]",
    "area_preta_grande_pct": "ha manchas pretas grandes: troque materiais pretos por escuros coloridos [3, 6]",
    "contorno_pct": "fora da faixa: abaixo = pouco contorno no mundo (motor/ink.ts); acima = linhas grossas demais [2]",
    "croma_iluminado_p50": "superficies iluminadas sem cor: suba a saturacao das cores pintadas (motor/paint.ts) [3, 6]; se o assunto principal for branco (torre, nuvem, roupa branca), e esperado",
    "croma_iluminado_p90": "faltam cores vivas: vermelho, verde, azul do ceu mais saturados [3, 6]",
    "saturacao_hsv_p50": "laranja demais no por do sol: tire saturacao das sombras e meios-tons [3, 4]",
    "fundo_desfocado_pct": "abaixo: use desfoque em closes e planos medios (dofAt); acima: desfoque em excesso [5]",
    "maior_parada_quadros": "a camera ficou parada: toda espera precisa de um avanco lento (push) [8]",
    "quadros_parados_pct": "muitos quadros sem movimento: adicione avancos lentos de camera nas esperas [8]",
}


# ------------------------------------------------------------------ cor
def srgb_to_lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lab_chroma(rgb):
    lin = srgb_to_lin(rgb)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = lin @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    a = 500 * (f[..., 0] - f[..., 1]); b = 200 * (f[..., 1] - f[..., 2])
    return np.hypot(a, b)


def medir_quadro(img, luz):
    im = img.convert("RGB")
    w, h = im.size
    s = 960 / max(w, h)  # tudo medido com o lado maior em 960 px
    im = im.resize((max(1, round(w * s)), max(1, round(h * s))), Image.BILINEAR)
    rgb = np.asarray(im, dtype=np.float32) / 255.0
    y = rgb @ np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)  # Y' (luma em sRGB)
    escuro = y < 0.12
    # contorno = escuro fino (some com uma abertura de ~5 px a 1080); area preta grande = escuro que sobrevive
    grande = ndi.binary_opening(escuro, structure=np.ones((5, 5), bool))
    fino = escuro & ~grande
    nao_tinta = y[~fino]
    croma = lab_chroma(rgb)
    iluminado = y >= np.median(y)  # >= para quadros chapados (ex.: flash branco) nao ficarem vazios
    mx = rgb.max(-1); mn = rgb.min(-1)
    sat = np.where(mx > 1e-4, (mx - mn) / np.maximum(mx, 1e-4), 0)
    r = {
        "brilho_mediano": float(np.median(y)),
        "quase_branco_p99": float(np.percentile(y, 99)),
        "pretos_p5": float(np.percentile(nao_tinta, 5)) if nao_tinta.size else 0.0,
        "area_preta_grande_pct": float(grande.mean() * 100),
        "contorno_pct": float(fino.mean() * 100),
        "croma_iluminado_p50": float(np.percentile(croma[iluminado], 50)),
        "croma_iluminado_p90": float(np.percentile(croma[iluminado], 90)),
    }
    if luz == "dourada":
        r["saturacao_hsv_p50"] = float(np.median(sat))
    r["_desfocado"] = fundo_desfocado(y)
    return r


def fundo_desfocado(y):
    """True quando as bordas da parte mais macia do quadro sao bem mais largas que as da parte mais nitida.
    Mede, em blocos de 48 px com contraste, a inclinacao maxima da borda dividida pelo contraste do bloco
    (aproximadamente 1 / largura da borda). Calibrado nos exemplos: < 0,30 = desfoque de lente visivel."""
    gy, gx = np.gradient(y)
    g = np.hypot(gx, gy)
    T = 48
    h, w = y.shape
    nit = []
    for i in range(0, h - T + 1, T):
        for j in range(0, w - T + 1, T):
            bloco = y[i:i + T, j:j + T]
            faixa = np.percentile(bloco, 99) - np.percentile(bloco, 1)
            if faixa < 0.15:  # bloco liso (ceu, parede lisa) nao conta
                continue
            nit.append(np.percentile(g[i:i + T, j:j + T], 99) / faixa)
    if len(nit) < 8:
        return False
    nit = np.sort(np.array(nit))
    k = max(2, len(nit) // 4)
    return bool(nit[:k].mean() < 0.30 * nit[-k:].mean())


# ------------------------------------------------------------------ video
def tamanho_video(path):
    p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    if p.returncode:
        sys.exit("ffprobe falhou: " + p.stderr[:300])
    w, h = (int(x) for x in p.stdout.strip().split(",")[:2])
    return w, h


def quadros_video(path, fps, lado=480):
    """Quadros do video com o lado maior em `lado` px (cor e desfoque: 960; movimento: 480)."""
    w0, h0 = tamanho_video(path)
    s = lado / max(w0, h0)
    w, h = max(2, round(w0 * s / 2) * 2), max(2, round(h0 * s / 2) * 2)
    vf = (f"fps={fps}," if fps else "") + f"scale={w}:{h}:flags=area"
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       capture_output=True)
    if p.returncode:
        sys.exit("ffmpeg falhou: " + p.stderr.decode()[:300])
    a = np.frombuffer(p.stdout, np.uint8)
    return a.reshape(-1, h, w, 3)


def medir_movimento(path):
    fr = quadros_video(path, None, lado=480).astype(np.float32).mean(-1)
    d = np.abs(np.diff(fr, axis=0)).mean(axis=(1, 2))  # niveis de cinza por quadro
    parado = d < 0.12
    maior, atual = 0, 0
    for p in parado:
        atual = atual + 1 if p else 0
        maior = max(maior, atual)
    return {"maior_parada_quadros": int(maior), "quadros_parados_pct": float(parado.mean() * 100), "_n": int(len(fr))}


# ------------------------------------------------------------------ relatorio
def veredito(nome, v, faixa):
    lo, hi, alo, ahi = faixa
    if lo <= v <= hi:
        nivel = "OK "
    elif alo <= v <= ahi:
        nivel = "~~ "
    else:
        nivel = "!! "
    alvo = (f">= {lo:g} (aceitavel >= {alo:g})" if hi >= 999 else f"{lo:g} a {hi:g} (aceitavel {alo:g} a {ahi:g})")
    linha = f"  {nivel} {nome:<24} {v:8.2f}   ideal {alvo}"
    if nivel != "OK ":
        linha += f"\n        -> {DICAS[nome]}"
    return nivel, linha


def dentro(v, faixa):
    return faixa[2] <= v <= faixa[3]


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0] not in ("fotos", "video"):
        sys.exit(__doc__)
    luz = "dia"
    if "--luz" in a:
        i = a.index("--luz"); luz = a[i + 1]; del a[i:i + 2]
    saida = None
    if "--json" in a:
        i = a.index("--json"); saida = a[i + 1]; del a[i:i + 2]
    modo, alvos = a[0], ALVOS[luz]
    res = {"luz": luz}
    if modo == "fotos":
        arqs = [f for p in a[1:] for f in sorted(glob.glob(p))]
        por = {f: medir_quadro(Image.open(f), luz) for f in arqs}
        res["quadros"] = por
        lista = list(por.values())
        print(f"{len(arqs)} fotos, luz {luz}")
        for f, r in por.items():
            ruins = [k for k in alvos if not dentro(r[k], alvos[k])]
            print(f"  {f}: " + ("ok" if not ruins else "fora do aceitavel: " + ", ".join(ruins))
                  + ("  [fundo desfocado]" if r["_desfocado"] else ""))
    else:
        fr = quadros_video(a[1], 4, lado=960)
        lista = [medir_quadro(Image.fromarray(q), luz) for q in fr]
        mov = medir_movimento(a[1])
        res["movimento"] = mov
        print(f"video {a[1]}: {mov['_n']} quadros, {len(lista)} amostras para cor, luz {luz}")
    media = {k: float(np.median([r[k] for r in lista])) for k in alvos}
    res["mediana"] = media
    print("\nResultado (mediana dos quadros):")
    cont = {"OK ": 0, "~~ ": 0, "!! ": 0}
    for k, faixa in alvos.items():
        nivel, linha = veredito(k, media[k], faixa); cont[nivel] += 1; print(linha)
    desf = 100 * float(np.mean([r["_desfocado"] for r in lista]))
    res["fundo_desfocado_pct"] = desf
    if modo == "video":
        for k in ("maior_parada_quadros", "quadros_parados_pct"):
            nivel, linha = veredito(k, res["movimento"][k], VIDEO_ALVOS[k]); cont[nivel] += 1; print(linha)
        nivel, linha = veredito("fundo_desfocado_pct", desf, VIDEO_ALVOS["fundo_desfocado_pct"]); cont[nivel] += 1
        print(linha)
    else:
        print(f"  --  fundo desfocado em {desf:.0f}% das fotos (no video inteiro o ideal e 20 a 45%)")
    print(f"\nOK = ideal: {cont['OK ']} | ~~ = aceitavel: {cont['~~ ']} | !! = fora: {cont['!! ']}")
    if saida:
        json.dump(res, open(saida, "w"), indent=1, default=float)


if __name__ == "__main__":
    main()
