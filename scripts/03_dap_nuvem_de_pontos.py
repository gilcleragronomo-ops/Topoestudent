"""
03_dap_nuvem_de_pontos.py - encontra os troncos numa nuvem de pontos
simulada e mede o DAP (diâmetro a 1,30 m do chão). Acompanha o módulo 05.

Passos (os mesmos de muitos métodos publicados, em versão simples):
  1) modelo do chão: o ponto mais baixo de cada célula de 1 m;
  2) altura de cada ponto acima do chão;
  3) fatia de 1,25 m a 1,35 m;
  4) agrupa os pontos da fatia que estão próximos (um grupo = um tronco);
  5) ajusta um círculo a cada grupo (método de Kåsa) e o diâmetro é o DAP.
Compara com o gabarito da simulação.

Uso:  python 03_dap_nuvem_de_pontos.py [nuvem.csv]
Requer: numpy
"""
import csv
import os
import sys

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, "..", "dados")
entrada = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    DADOS, "parcela_simulada_nuvem.csv")

pts = np.loadtxt(entrada, delimiter=",", skiprows=1)
print(f"Nuvem lida: {len(pts)} pontos")

# 1) chão: mínimo de z por célula de 1 m
cel = 1.0
ix = np.floor(pts[:, 0] / cel).astype(int)
iy = np.floor(pts[:, 1] / cel).astype(int)
nx, ny = ix.max() + 1, iy.max() + 1
chao = np.full((nx, ny), np.inf)
np.minimum.at(chao, (ix, iy), pts[:, 2])
# preenche células vazias com a média dos vizinhos
vazias = ~np.isfinite(chao)
if vazias.any():
    chao[vazias] = np.nanmean(np.where(np.isfinite(chao), chao, np.nan))

# 2) altura acima do chão
alt = pts[:, 2] - chao[ix, iy]

# 3) fatia do DAP
fatia = pts[(alt > 1.25) & (alt < 1.35)][:, :2]
print(f"Pontos na fatia de 1,25-1,35 m: {len(fatia)}")

# 4) agrupamento por vizinhança numa grade de 10 cm
passo = 0.10
gx = np.floor(fatia[:, 0] / passo).astype(int)
gy = np.floor(fatia[:, 1] / passo).astype(int)
celulas = {}
for k, c in enumerate(zip(gx, gy)):
    celulas.setdefault(c, []).append(k)
rotulo = {}
grupo = 0
for c in celulas:
    if c in rotulo:
        continue
    grupo += 1
    pilha = [c]
    rotulo[c] = grupo
    while pilha:
        a, b = pilha.pop()
        for da in (-1, 0, 1):
            for db in (-1, 0, 1):
                viz = (a + da, b + db)
                if viz in celulas and viz not in rotulo:
                    rotulo[viz] = grupo
                    pilha.append(viz)
ponto_grupo = np.array([rotulo[c] for c in zip(gx, gy)])


# 5) ajuste de círculo (Kåsa): x² + y² + D x + E y + F = 0
def circulo(xy):
    x, y = xy[:, 0], xy[:, 1]
    M = np.c_[x, y, np.ones_like(x)]
    D, E, F = np.linalg.lstsq(M, -(x**2 + y**2), rcond=None)[0]
    cx, cy = -D / 2, -E / 2
    r = np.sqrt(cx**2 + cy**2 - F)
    resid = np.abs(np.hypot(x - cx, y - cy) - r)
    return cx, cy, r, resid.mean()


troncos = []
for gr in np.unique(ponto_grupo):
    xy = fatia[ponto_grupo == gr]
    if len(xy) < 30:          # poucos pontos: provavelmente folha ou ruído
        continue
    cx, cy, r, erro = circulo(xy)
    if 0.03 < r < 0.60 and erro < 0.02:
        troncos.append((cx, cy, 2 * r * 100, len(xy), erro))

# compara com o gabarito
gab = []
cam_gab = os.path.join(DADOS, "parcela_simulada_gabarito.csv")
if os.path.exists(cam_gab):
    with open(cam_gab, encoding="utf-8") as f:
        gab = [(r["arvore"], float(r["x"]), float(r["y"]), float(r["dap_cm"]))
               for r in csv.DictReader(f)]

print(f"\nTroncos encontrados: {len(troncos)}\n")
print(f"{'x':>7} {'y':>7} {'DAP (cm)':>9} {'pontos':>7} | gabarito  DAP real  erro")
erros = []
for cx, cy, d, npt, _ in sorted(troncos, key=lambda t: (round(t[0]), t[1])):
    txt = ""
    if gab:
        nome, gxr, gyr, dr = min(gab, key=lambda q: np.hypot(q[1] - cx, q[2] - cy))
        if np.hypot(gxr - cx, gyr - cy) < 0.5:
            erros.append(d - dr)
            txt = f"{nome:>9} {dr:8.1f} {d - dr:+5.1f}"
    print(f"{cx:7.2f} {cy:7.2f} {d:9.1f} {npt:7d} | {txt}")
if erros:
    e = np.array(erros)
    print(f"\nErro médio {e.mean():+.2f} cm, erro absoluto médio "
          f"{np.abs(e).mean():.2f} cm em {len(e)} árvores.")
