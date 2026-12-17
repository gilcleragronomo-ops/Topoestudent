"""
01_converter_utm.py - converte os vértices do Sítio Exemplo de
coordenadas geodésicas (SIRGAS2000) para UTM e volta, mostrando o erro
da ida e volta. Acompanha a aula 02 do módulo 01.

Uso:  python 01_converter_utm.py [arquivo.csv]
Sem argumento, usa dados/sitio_exemplo_vertices.csv.
Saída: dados/saida/sitio_exemplo_utm.csv
"""
import csv
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import geo_utils as g  # noqa: E402

entrada = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    AQUI, "..", "dados", "sitio_exemplo_vertices.csv")
pasta_saida = os.path.join(AQUI, "..", "dados", "saida")
os.makedirs(pasta_saida, exist_ok=True)
saida = os.path.join(pasta_saida, "sitio_exemplo_utm.csv")

with open(entrada, encoding="utf-8") as f:
    vertices = list(csv.DictReader(f))

print(f"{'vértice':<12} {'latitude':>18} {'longitude':>18} "
      f"{'E (m)':>12} {'N (m)':>13} fuso  volta(mm)")
linhas = []
for v in vertices:
    lat, lon = float(v["latitude"]), float(v["longitude"])
    E, N, fuso, hemi = g.geodesicas_para_utm(lat, lon)
    lat2, lon2 = g.utm_para_geodesicas(E, N, fuso, hemi)
    # diferença da ida e volta convertida em milímetros (1" ~ 30,9 m)
    erro_mm = max(abs(lat2 - lat), abs(lon2 - lon)) * 111_320 * 1000
    print(f"{v['codigo']:<12} {g.gms(lat):>18} {g.gms(lon):>18} "
          f"{E:12.3f} {N:13.3f} {fuso}{hemi}  {erro_mm:8.4f}")
    linhas.append({"codigo": v["codigo"], "E": f"{E:.3f}", "N": f"{N:.3f}",
                   "fuso": f"{fuso}{hemi}"})

with open(saida, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["codigo", "E", "N", "fuso"])
    w.writeheader()
    w.writerows(linhas)
print("\nArquivo gravado:", os.path.normpath(saida))
print("Fuso 21S em SIRGAS2000 = EPSG:31981 (use esse código no QGIS).")
