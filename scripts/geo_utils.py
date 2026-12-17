"""
geo_utils.py - funções de geodésia para estudo, só com Python puro (math).

Conteúdo:
  - constantes do elipsoide GRS80 (usado pelo SIRGAS2000)
  - geodésicas (lat, lon) <-> UTM (série de Krüger, precisão submilimétrica no fuso)
  - geodésicas (lat, lon, h) -> geocêntricas cartesianas (X, Y, Z)
  - geocêntricas -> Sistema Geodésico Local (SGL, coordenadas E, N, U)
  - área de polígono pela fórmula de Gauss (shoelace)

Licença: MIT (veja LICENSE na raiz do repositório).
Objetivo didático: o código foi escrito para ser lido. Para trabalho
profissional, use bibliotecas consolidadas (pyproj/PROJ) e o software
oficial de cada órgão.
"""
import math

# ---------------------------------------------------------------
# Elipsoide GRS80 (SIRGAS2000) - IBGE, Resolução PR nº 1/2005
# ---------------------------------------------------------------
A = 6378137.0                 # semieixo maior (m)
F = 1 / 298.257222101         # achatamento
E2 = F * (2 - F)              # primeira excentricidade ao quadrado
K0 = 0.9996                   # fator de escala no meridiano central (UTM)
FALSO_LESTE = 500000.0
FALSO_NORTE_SUL = 10000000.0  # somado no hemisfério sul


def meridiano_central(fuso):
    """Longitude (graus) do meridiano central de um fuso UTM."""
    return -183.0 + 6.0 * fuso


def fuso_utm(lon):
    """Fuso UTM (1 a 60) de uma longitude em graus."""
    return int((lon + 180.0) // 6.0) + 1


# Coeficientes da série de Krüger (Karney, 2011), calculados uma vez
_n = F / (2 - F)
_A_ret = A / (1 + _n) * (1 + _n**2 / 4 + _n**4 / 64)
_alfa = [
    _n / 2 - 2 * _n**2 / 3 + 5 * _n**3 / 16,
    13 * _n**2 / 48 - 3 * _n**3 / 5,
    61 * _n**3 / 240,
]
_beta = [
    _n / 2 - 2 * _n**2 / 3 + 37 * _n**3 / 96,
    _n**2 / 48 + _n**3 / 15,
    17 * _n**3 / 480,
]
_delta = [
    2 * _n - 2 * _n**2 / 3 - 2 * _n**3,
    7 * _n**2 / 3 - 8 * _n**3 / 5,
    56 * _n**3 / 15,
]


def geodesicas_para_utm(lat, lon, fuso=None):
    """
    Converte latitude e longitude (graus decimais, SIRGAS2000) para UTM.
    Retorna (E, N, fuso, hemisferio). Latitude sul é negativa.
    """
    if fuso is None:
        fuso = fuso_utm(lon)
    phi = math.radians(lat)
    dlam = math.radians(lon - meridiano_central(fuso))
    e = math.sqrt(E2)
    t = math.sinh(math.atanh(math.sin(phi)) - e * math.atanh(e * math.sin(phi)))
    xi_l = math.atan2(t, math.cos(dlam))
    eta_l = math.atanh(math.sin(dlam) / math.sqrt(1 + t * t))
    xi, eta = xi_l, eta_l
    for j, a in enumerate(_alfa, start=1):
        xi += a * math.sin(2 * j * xi_l) * math.cosh(2 * j * eta_l)
        eta += a * math.cos(2 * j * xi_l) * math.sinh(2 * j * eta_l)
    E = FALSO_LESTE + K0 * _A_ret * eta
    N = K0 * _A_ret * xi
    hemisferio = "S" if lat < 0 else "N"
    if hemisferio == "S":
        N += FALSO_NORTE_SUL
    return E, N, fuso, hemisferio


def utm_para_geodesicas(E, N, fuso, hemisferio="S"):
    """Converte UTM (m) para latitude e longitude (graus decimais)."""
    if hemisferio.upper() == "S":
        N -= FALSO_NORTE_SUL
    xi = N / (K0 * _A_ret)
    eta = (E - FALSO_LESTE) / (K0 * _A_ret)
    xi_l, eta_l = xi, eta
    for j, b in enumerate(_beta, start=1):
        xi_l -= b * math.sin(2 * j * xi) * math.cosh(2 * j * eta)
        eta_l -= b * math.cos(2 * j * xi) * math.sinh(2 * j * eta)
    chi = math.asin(math.sin(xi_l) / math.cosh(eta_l))
    phi = chi
    for j, d in enumerate(_delta, start=1):
        phi += d * math.sin(2 * j * chi)
    lam = math.atan2(math.sinh(eta_l), math.cos(xi_l))
    return math.degrees(phi), meridiano_central(fuso) + math.degrees(lam)


def geodesicas_para_geocentricas(lat, lon, h=0.0):
    """(lat, lon em graus; h elipsoidal em m) -> (X, Y, Z) em metros."""
    phi, lam = math.radians(lat), math.radians(lon)
    N = A / math.sqrt(1 - E2 * math.sin(phi) ** 2)  # grande normal
    X = (N + h) * math.cos(phi) * math.cos(lam)
    Y = (N + h) * math.cos(phi) * math.sin(lam)
    Z = (N * (1 - E2) + h) * math.sin(phi)
    return X, Y, Z


def geocentricas_para_sgl(X, Y, Z, lat0, lon0, h0=0.0):
    """
    Converte (X, Y, Z) para o Sistema Geodésico Local com origem em
    (lat0, lon0, h0). Retorna (e, n, u): leste, norte e "para cima", em metros.
    """
    X0, Y0, Z0 = geodesicas_para_geocentricas(lat0, lon0, h0)
    dX, dY, dZ = X - X0, Y - Y0, Z - Z0
    phi, lam = math.radians(lat0), math.radians(lon0)
    e = -math.sin(lam) * dX + math.cos(lam) * dY
    n = (-math.sin(phi) * math.cos(lam) * dX
         - math.sin(phi) * math.sin(lam) * dY
         + math.cos(phi) * dZ)
    u = (math.cos(phi) * math.cos(lam) * dX
         + math.cos(phi) * math.sin(lam) * dY
         + math.sin(phi) * dZ)
    return e, n, u


def area_gauss(xs, ys):
    """Área (m²) de um polígono fechado pela fórmula de Gauss (shoelace)."""
    n = len(xs)
    s = 0.0
    for i in range(n):
        j = (i + 1) % n
        s += xs[i] * ys[j] - xs[j] * ys[i]
    return abs(s) / 2.0


def perimetro(xs, ys):
    """Perímetro (m) de um polígono fechado."""
    n = len(xs)
    return sum(math.hypot(xs[(i + 1) % n] - xs[i], ys[(i + 1) % n] - ys[i])
               for i in range(n))


def gms(graus):
    """Graus decimais -> texto em graus, minutos e segundos."""
    sinal = "-" if graus < 0 else ""
    g = abs(graus)
    gi = int(g)
    m = (g - gi) * 60
    mi = int(m)
    s = (m - mi) * 60
    return f"{sinal}{gi}°{mi:02d}'{s:07.4f}\""
