# Módulo 03 · Georreferenciamento de imóveis rurais (INCRA/SIGEF)

Base legal e técnica (conferida em dezembro de 2026):

- **Lei nº 10.267/2001:** criou a certificação do georreferenciamento de
  imóveis rurais, feita pelo INCRA.
- **Manual Técnico para Georreferenciamento de Imóveis Rurais, 2ª edição:**
  aprovado pela Portaria INCRA nº 2.502, de 22/12/2022, em vigor desde
  30/12/2022.
- **Manual para Gestão da Certificação, 2ª edição:** Portaria INCRA nº 3/2023.
- **SIGEF:** sistema onde o profissional credenciado envia os dados.

## O que o Manual Técnico (2ª ed.) exige, em resumo

| Tema | Regra | Item do manual |
|---|---|---|
| Referencial | SIRGAS2000, coordenadas geodésicas (φ, λ, h) | 1.4 e 1.4.2 |
| Precisão em limite artificial (cerca, muro, estrada) | 0,50 m ou melhor | 1.4.4 |
| Precisão em limite natural (rio, córrego, crista) | 3,00 m ou melhor | 1.4.4 |
| Precisão em limite inacessível | 7,50 m ou melhor | 1.4.4 |
| Vértice tipo **M** | posicionado diretamente e materializado por marco | 2.4.2 |
| Vértice tipo **P** | posicionado diretamente, sem marco | 2.4.2 |
| Vértice tipo **V** | posicionado indiretamente (ex.: sensoriamento remoto) | 2.4.2 |
| Área | calculada no Sistema Geodésico Local (SGL) | 1.4.6 e 3.8.3 |

A precisão planimétrica é a resultante dos desvios-padrão da latitude e da
longitude: √(σφ² + σλ²), em metros. A altitude não entra nessa conta.

> Sempre confira o manual vigente no site do INCRA antes de um trabalho
> real. Esta tabela é um resumo para estudo.

## Roteiro das aulas (a escrever)

| Aula | Tema |
|---|---|
| 01 | O que é certificação e por que existe |
| 02 | Tipos de limite e de vértice, com exemplos de campo |
| 03 | Precisão posicional: de onde vêm os σ e como conferir |
| 04 | Área no SGL x área na UTM (com o script abaixo) |
| 05 | Planilha ODS do SIGEF: estrutura e erros comuns |
| 06 | Confrontantes, sobreposição e análise do SIGEF |

## Prática já disponível

`scripts/02_area_utm_vs_sgl.py` (opção 2 do `INICIAR.bat`): usa o Sítio
Exemplo fictício para

1. conferir se cada vértice atende à precisão do seu tipo de limite;
2. calcular a área na UTM e no SGL (origem na média das coordenadas) e
   mostrar a diferença.

Resultado esperado: cerca de 60,9 ha, com a área na UTM uns 356 m² menor que
no SGL. Pergunta para discussão: por que a diferença tem esse sinal neste
lugar do fuso, e o que acontece com um imóvel na borda do fuso?

## Fonte

- INCRA. Manual Técnico para Georreferenciamento de Imóveis Rurais, 2ª ed.:
  https://sigef.incra.gov.br/static/documentos/manual_geo_imoveis.pdf
- INCRA. Certificação de imóvel rural:
  https://www.gov.br/incra/pt-br/assuntos/governanca-fundiaria/certificacao-imoveis
