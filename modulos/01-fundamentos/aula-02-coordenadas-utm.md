# Aula 02 · Projeção UTM

## 1. Por que projetar

Latitude e longitude estão em graus, numa superfície curva. Para medir
distâncias com régua, desenhar no CAD ou calcular áreas rapidamente,
"achatamos" o elipsoide num plano. Isso é uma **projeção cartográfica**, e
toda projeção deforma alguma coisa: distância, área ou forma.

A **UTM** (Universal Transversa de Mercator) é a projeção mais usada no
campo no Brasil. Ela preserva os ângulos (é *conforme*) e mantém a
deformação pequena dividindo o mundo em faixas estreitas.

## 2. Fusos

- O mundo é dividido em **60 fusos** de 6° de longitude.
- Cada fuso tem um **meridiano central (MC)**: MC = −183° + 6° × fuso.
- O Brasil ocupa os fusos **18 a 25**.

| Fuso | Meridiano central | Exemplos de estados |
|---|---|---|
| 21 | −57° | MT (oeste), MS (oeste) |
| 22 | −51° | MT (leste), GO, MS (leste) |
| 23 | −45° | MG, SP (leste), BA (oeste) |

Fórmula para achar o fuso a partir da longitude λ (em graus):

> fuso = parte inteira de ((λ + 180) / 6) + 1

## 3. Coordenadas E e N

- **E (Este):** o MC recebe E = 500.000 m (falso leste), para não haver
  valores negativos.
- **N (Norte):** no hemisfério sul, o equador recebe N = 10.000.000 m
  (falso norte). Por isso as coordenadas N no Brasil ao sul do equador são
  "números grandes", como 8.432.000 m.

Uma coordenada UTM só está completa com o **fuso e o hemisfério**: o par
E = 612.000, N = 8.432.000 existe em todos os 60 fusos.

## 4. Fator de escala

No meridiano central, as distâncias na projeção são **reduzidas** pelo fator
k₀ = 0,9996. Afastando-se do MC, k aumenta: passa de 1 a cerca de 180 km do
MC e chega a ~1,001 na borda do fuso. Em resumo:

- uma distância na UTM **não** é a distância no terreno;
- uma área na UTM é multiplicada, aproximadamente, por k².

É por isso que o INCRA passou a pedir o cálculo de área no **Sistema
Geodésico Local (SGL)**, assunto do módulo 03.

## 5. Códigos EPSG

Programas como QGIS e ArcGIS identificam os sistemas por um código EPSG.
Os mais usados com SIRGAS2000:

| Sistema | EPSG |
|---|---|
| SIRGAS 2000 geográficas (lat/lon) | 4674 |
| SIRGAS 2000 / UTM fuso 21S | 31981 |
| SIRGAS 2000 / UTM fuso 22S | 31982 |
| SIRGAS 2000 / UTM fuso 23S | 31983 |
| SIRGAS 2000 / UTM fuso 24S | 31984 |

Regra prática para o hemisfério sul: EPSG = 31960 + fuso (vale do 17S ao
25S). Cuidado: **31981 é o fuso 21 Sul**; o fuso 21 Norte é outro código.

## 6. Prática

1. Rode `INICIAR.bat` e escolha a opção **1**, ou no terminal:
   `python scripts/01_converter_utm.py`
2. O script lê `dados/sitio_exemplo_vertices.csv`, converte os 8 vértices
   para UTM, converte de volta e mostra o erro da ida e volta (em mm).
3. Abra o QGIS, adicione `dados/saida/sitio_exemplo_utm.csv` como camada de
   texto delimitado, com X = E, Y = N e SRC EPSG:31981. Os pontos devem
   cair no mesmo lugar que o CSV original aberto com EPSG:4674.

## 7. Exercícios

1. Qual o fuso e o meridiano central de um ponto em λ = −55,96°?
2. Um ponto está a 150 km a leste do MC. A distância medida na UTM entre
   dois marcos ali é maior ou menor que a distância real no elipsoide?
3. Um colega carregou pontos de Mato Grosso com EPSG:31975 e eles
   apareceram no Hemisfério Norte. O que aconteceu?

<details><summary>Respostas</summary>

1. fuso = int((−55,96 + 180) / 6) + 1 = 21; MC = −183 + 6 × 21 = −57°.
2. A 150 km, k ainda é ligeiramente menor que 1, então a distância na UTM
   fica um pouco **menor** (k passa de 1 por volta de 180 km do MC).
3. 31975 é o fuso 21 **Norte**. O certo é 31981 (21 Sul).

</details>

## Fontes (conferidas em dezembro de 2026)

- Parâmetros GRS80: IBGE, Resolução PR nº 1/2005.
- Códigos EPSG: base de dados EPSG, consultada pela biblioteca PROJ (pyproj).
- As fórmulas da UTM em `geo_utils.py` seguem a série de Krüger
  (Karney, C. F. F., *Transverse Mercator with an accuracy of a few
  nanometers*, Journal of Geodesy, 2011).
