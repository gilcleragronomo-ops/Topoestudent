"""
gerar_dados_exemplo.py - recria os dados fictícios da pasta dados/.

Tudo aqui é inventado: o "Sítio Exemplo" não existe e as coordenadas não
correspondem a nenhum imóvel cadastrado. A nuvem de pontos é simulada.
Rodar este script de novo gera exatamente os mesmos arquivos (semente fixa).

Uso:  python gerar_dados_exemplo.py
Requer: numpy (só para a nuvem de pontos).
"""
import csv
import math
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import geo_utils as g  # noqa: E402

DADOS = os.path.join(AQUI, "..", "dados")


def gerar_vertices():
    """Perímetro fictício de ~61 ha no fuso 21S, em coordenadas geodésicas."""
    rnd = random.Random(2026)
    # vértices em UTM (fuso 21S), desenhados à mão: frente para estrada
    # (limite artificial, cerca), fundo no córrego (limite natural)
    utm = [
        (612000.0, 8432000.0, "M", "artificial", "cerca"),
        (612820.0, 8432060.0, "M", "artificial", "cerca"),
        (613050.0, 8431700.0, "M", "artificial", "cerca"),
        (613010.0, 8431480.0, "P", "natural", "margem do córrego"),
        (612760.0, 8431390.0, "P", "natural", "margem do córrego"),
        (612480.0, 8431420.0, "P", "natural", "margem do córrego"),
        (612230.0, 8431350.0, "V", "inacessível", "brejo"),
        (611960.0, 8431600.0, "M", "artificial", "cerca"),
    ]
    sigma = {"artificial": 0.03, "natural": 0.35, "inacessível": 2.10}
    linhas = []
    for i, (E, N, tipo, limite, desc) in enumerate(utm, start=1):
        lat, lon = g.utm_para_geodesicas(E, N, 21, "S")
        h = 312.0 + rnd.uniform(-4, 4)
        s = sigma[limite]
        linhas.append({
            "codigo": f"EXM-{tipo}-{i:04d}",
            "tipo_vertice": tipo,
            "tipo_limite": limite,
            "descricao": desc,
            "latitude": f"{lat:.9f}",
            "longitude": f"{lon:.9f}",
            "altitude_elipsoidal_m": f"{h:.3f}",
            "sigma_lat_m": f"{s * rnd.uniform(0.6, 1.0):.3f}",
            "sigma_lon_m": f"{s * rnd.uniform(0.6, 1.0):.3f}",
            "sigma_h_m": f"{2 * s * rnd.uniform(0.6, 1.0):.3f}",
        })
    caminho = os.path.join(DADOS, "sitio_exemplo_vertices.csv")
    with open(caminho, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0].keys()))
        w.writeheader()
        w.writerows(linhas)
    print("gravado:", caminho)


def gerar_nuvem():
    """Parcela simulada de 20 m x 20 m com árvores, terreno inclinado e ruído."""
    import numpy as np
    rng = np.random.default_rng(2026)
    pts = []
    # terreno: plano inclinado (5%) com ondulação leve
    gx, gy = rng.uniform(0, 20, 60000), rng.uniform(0, 20, 60000)
    chao = lambda x, y: 0.05 * x + 0.02 * y + 0.15 * np.sin(x / 3) * np.cos(y / 4)
    pts.append(np.c_[gx, gy, chao(gx, gy) + rng.normal(0, 0.02, gx.size)])
    # árvores num grid 4 x 4 com variação (espaçamento ~5 m, como um plantio)
    gabarito = []
    k = 0
    for i in range(4):
        for j in range(4):
            k += 1
            cx = 2.5 + 5 * i + rng.uniform(-0.6, 0.6)
            cy = 2.5 + 5 * j + rng.uniform(-0.6, 0.6)
            dap = rng.uniform(0.12, 0.32)          # diâmetro a 1,30 m (m)
            altura = rng.uniform(9, 16)
            z0 = chao(cx, cy)
            # tronco: cilindro que afina (conicidade 1 cm por metro)
            n = 5000
            zz = rng.uniform(0, altura * 0.7, n)
            r = (dap / 2) * (1 + 0.01 * (1.3 - zz) / (dap / 2) * 0.5)
            r = np.clip(r, 0.02, None)
            # o scanner vê melhor o lado voltado para o centro da parcela
            ang = rng.uniform(0, 2 * np.pi, n)
            tx = cx + (r + rng.normal(0, 0.008, n)) * np.cos(ang)
            ty = cy + (r + rng.normal(0, 0.008, n)) * np.sin(ang)
            pts.append(np.c_[tx, ty, z0 + zz])
            # copa: nuvem difusa no topo
            m = 3000
            cr = rng.uniform(1.5, 2.5)
            cz = rng.uniform(altura * 0.6, altura, m)
            ca = rng.uniform(0, 2 * np.pi, m)
            cd = cr * np.sqrt(rng.uniform(0, 1, m))
            pts.append(np.c_[cx + cd * np.cos(ca), cy + cd * np.sin(ca), z0 + cz])
            gabarito.append((f"A{k:02d}", round(cx, 3), round(cy, 3),
                             round(dap * 100, 1), round(altura, 1)))
    # ruído: folhas e pontos soltos no ar
    nr = 3000
    pts.append(np.c_[rng.uniform(0, 20, nr), rng.uniform(0, 20, nr),
                     rng.uniform(0.3, 12, nr)])
    nuvem = np.vstack(pts)
    nuvem = nuvem[(nuvem[:, 0] >= 0) & (nuvem[:, 0] <= 20)
                  & (nuvem[:, 1] >= 0) & (nuvem[:, 1] <= 20)]
    caminho = os.path.join(DADOS, "parcela_simulada_nuvem.csv")
    np.savetxt(caminho, nuvem, fmt="%.3f", delimiter=",",
               header="x,y,z", comments="")
    print("gravado:", caminho, f"({len(nuvem)} pontos)")
    cam_g = os.path.join(DADOS, "parcela_simulada_gabarito.csv")
    with open(cam_g, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["arvore", "x", "y", "dap_cm", "altura_m"])
        w.writerows(gabarito)
    print("gravado:", cam_g)


if __name__ == "__main__":
    os.makedirs(DADOS, exist_ok=True)
    gerar_vertices()
    gerar_nuvem()
