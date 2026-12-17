# Aula 01 · Sistemas de referência e o SIRGAS2000

## 1. O problema

Uma coordenada sozinha não diz nada. "Latitude −14,18°" só tem sentido se
soubermos **em relação a quê**: qual modelo da Terra, com qual origem e
quais eixos. Esse conjunto é o **sistema geodésico de referência** (ou
referencial geodésico). O mesmo ponto no chão tem coordenadas diferentes em
referenciais diferentes, às vezes com dezenas de metros de diferença.

## 2. Três superfícies

A Terra real tem uma forma irregular. Para medir, usamos três superfícies:

- **Superfície física:** o terreno onde pisamos. É onde fazemos as medições.
- **Geoide:** a superfície do nível médio dos mares prolongada sob os
  continentes. É irregular, porque acompanha a gravidade. É a referência das
  altitudes "do mapa".
- **Elipsoide:** um modelo matemático simples (uma elipse girando em torno do
  eixo menor). É sobre ele que calculamos latitude e longitude.

O elipsoide é definido por dois números: o **semieixo maior (a)** e o
**achatamento (f)**.

## 3. O SIRGAS2000

O referencial oficial do Brasil é o **SIRGAS2000** (Sistema de Referência
Geocêntrico para as Américas), adotado pela Resolução do Presidente do IBGE
nº 1, de 25 de fevereiro de 2005. Ele usa o elipsoide **GRS80**:

| Parâmetro | Valor |
|---|---|
| Semieixo maior (a) | 6.378.137 m |
| Achatamento (f) | 1 / 298,257222101 |
| Época de referência | 2000,4 |
| Origem | centro de massa da Terra (geocêntrico) |

A resolução permitiu usar o SIRGAS2000 junto com os referenciais antigos
(SAD 69 e Córrego Alegre) por até dez anos. Depois disso, o SIRGAS2000
passou a ser o único oficial. Por isso, mapas e memoriais antigos em SAD 69
precisam ser **transformados** antes de serem comparados com levantamentos
novos (assunto da aula 03).

> **Por que "geocêntrico" importa?** Os satélites GNSS orbitam em torno do
> centro de massa da Terra. Um referencial com origem nesse centro conversa
> diretamente com o GNSS. O SAD 69 tinha origem deslocada, o que gera
> diferenças de dezenas de metros em relação ao SIRGAS2000.

## 4. Três jeitos de escrever a mesma posição

1. **Geodésicas (φ, λ, h):** latitude, longitude e altitude elipsoidal.
   É o formato exigido pelo INCRA nos memoriais.
2. **Geocêntricas cartesianas (X, Y, Z):** metros a partir do centro da Terra.
   É o que o receptor GNSS calcula internamente.
3. **Planas ou projetadas (E, N):** metros num plano, como a UTM. São
   práticas no campo e no CAD, mas carregam deformação (aula 02).

O script `scripts/geo_utils.py` tem as funções
`geodesicas_para_geocentricas` e `geodesicas_para_utm`. Abra e leia: as
fórmulas estão comentadas.

## 5. Altitude do GNSS ≠ altitude do mapa

O GNSS entrega a **altitude elipsoidal (h)**, medida até o elipsoide. A
altitude usada em mapas, projetos de irrigação e estradas é a **altitude
física**, ligada ao nível do mar. A diferença entre elas varia de lugar
para lugar e pode passar de 20 metros no Brasil.

O IBGE publica o modelo **hgeoHNOR2020** (lançado em agosto de 2021), que dá
o fator de conversão η para cada lugar do país:

> **H<sub>N</sub> = h − η**

onde H<sub>N</sub> é a altitude normal, compatível com a rede altimétrica
oficial (REALT-2018, com datums verticais de Imbituba e Santana). O modelo
anterior, MAPGEO2015, segue servindo de base e ainda vale no extremo oeste
do país.

## 6. Exercícios

1. Um colega diz que "o GPS marcou 312 m de altitude, então a área fica a
   312 m acima do mar". O que está errado na frase?
2. Usando a fórmula da grande normal
   N = a / √(1 − e² sen² φ), com e² = f(2 − f), calcule N para φ = −14° no
   GRS80. Confira lendo a função `geodesicas_para_geocentricas`, que usa a mesma fórmula.
3. Por que um memorial descritivo de 1995 pode não "bater" com um
   levantamento GNSS de hoje, mesmo que os dois estejam certos?

<details><summary>Respostas</summary>

1. O GNSS dá a altitude elipsoidal. Para ter a altitude acima do nível do
   mar, é preciso descontar η (hgeoHNOR2020).
2. N ≈ 6.379.386,8 m.
3. Porque provavelmente está em SAD 69 ou Córrego Alegre; é preciso
   transformar para SIRGAS2000 antes de comparar.

</details>

## Fontes (conferidas em dezembro de 2026)

- IBGE. Resolução PR nº 1, de 25/02/2005 (SIRGAS2000):
  https://anda.ibge.gov.br/images/inde/rpr_01_25fev2005.pdf
- IBGE. hgeoHNOR2020, modelo de conversão de altitudes:
  https://www.ibge.gov.br/geociencias/informacoes-sobre-posicionamento-geodesico/servicos-para-posicionamento-geodesico/31283-hgeohnor2020-modeloconversaoaltitudesgeometricasgnss-datumverticalsgb.html
