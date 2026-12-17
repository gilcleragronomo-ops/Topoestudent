"""
02_area_utm_vs_sgl.py - calcula a área do Sítio Exemplo de duas formas:
  1) no plano UTM (o jeito antigo, com a deformação da projeção);
  2) no Sistema Geodésico Local (SGL), como pede o Manual Técnico de
     Georreferenciamento do INCRA (2ª edição, 2022, itens 1.4.6 e 3.8.3).
Também confere se a precisão de cada vértice atende ao limite do seu tipo.
Acompanha o módulo 03.

Uso:  python 02_area_utm_vs_sgl.py [arquivo.csv]
"""
import csv
import math
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import geo_utils as g  # noqa: E402

# Precisão posicional exigida (m) - Manual Técnico INCRA 2ª ed., item 1.4.4
LIMITE = {"artificial": 0.50, "natural": 3.00, "inacessível": 7.50}

entrada = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    AQUI, "..", "dados", "sitio_exemplo_vertices.csv")
with open(entrada, encoding="utf-8") as f:
    v = list(csv.DictReader(f))

lat = [float(x["latitude"]) for x in v]
lon = [float(x["longitude"]) for x in v]
h = [float(x["altitude_elipsoidal_m"]) for x in v]

# 1) UTM
utm = [g.geodesicas_para_utm(a, b) for a, b in zip(lat, lon)]
E = [u[0] for u in utm]
N = [u[1] for u in utm]
area_utm = g.area_gauss(E, N)

# 2) SGL com origem na média das coordenadas
lat0, lon0, h0 = sum(lat) / len(lat), sum(lon) / len(lon), sum(h) / len(h)
sgl = [g.geocentricas_para_sgl(*g.geodesicas_para_geocentricas(a, b, c),
                               lat0, lon0, h0)
       for a, b, c in zip(lat, lon, h)]
e = [s[0] for s in sgl]
n = [s[1] for s in sgl]
area_sgl = g.area_gauss(e, n)

print("Precisão dos vértices (resultante horizontal = raiz de σlat² + σlon²)")
for x in v:
    res = math.hypot(float(x["sigma_lat_m"]), float(x["sigma_lon_m"]))
    lim = LIMITE[x["tipo_limite"]]
    ok = "atende" if res <= lim else "NÃO atende"
    print(f"  {x['codigo']:<12} {x['tipo_limite']:<12} {res:6.3f} m "
          f"(limite {lim:.2f} m)  {ok}")

print()
print(f"Área no plano UTM : {area_utm:14.2f} m²  = {area_utm / 1e4:10.4f} ha")
print(f"Área no SGL       : {area_sgl:14.2f} m²  = {area_sgl / 1e4:10.4f} ha")
dif = area_utm - area_sgl
print(f"Diferença         : {dif:14.2f} m²  ({100 * dif / area_sgl:+.3f} %)")
print(f"Perímetro no SGL  : {g.perimetro(e, n):14.2f} m")
k = 0.9996  # fator de escala no meridiano central
print("\nPor que a diferença? No UTM, as distâncias são multiplicadas pelo")
print(f"fator de escala (k = {k} no meridiano central, maior nas bordas do fuso),")
print("e a área cresce com k². O SGL trabalha na superfície próxima ao terreno.")
