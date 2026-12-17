# Módulo 05 · Nuvem de pontos: do scanner ao DAP

Roteiro das aulas (a escrever):

| Aula | Tema |
|---|---|
| 01 | O que é uma nuvem de pontos: LiDAR aéreo, terrestre (TLS), móvel (SLAM) e fotogrametria |
| 02 | Formatos: LAS/LAZ, E57, PLY, CSV; o que é classe, intensidade e retorno |
| 03 | Georreferenciar uma nuvem com pontos de controle GNSS |
| 04 | Limpeza: ruído, pontos soltos e classificação do chão |
| 05 | Do chão ao modelo digital de terreno (MDT) e de altura |
| 06 | Inventário florestal: encontrar troncos e medir o DAP |

Ferramentas livres que as aulas vão usar: CloudCompare, QGIS, PDAL e Python
(`numpy`, e opcionalmente `laspy`).

## Prática já disponível

`scripts/03_dap_nuvem_de_pontos.py` (opção 3 do `INICIAR.bat`) lê uma
**parcela simulada** de 20 m × 20 m (`dados/parcela_simulada_nuvem.csv`,
cerca de 190 mil pontos, com chão inclinado, 16 árvores, copas e ruído) e:

1. faz um modelo simples do chão (ponto mais baixo por célula de 1 m);
2. calcula a altura de cada ponto acima do chão;
3. corta a fatia de 1,25 a 1,35 m;
4. agrupa os pontos próximos (cada grupo é um tronco);
5. ajusta um círculo a cada grupo (método de Kåsa) e dá o DAP.

O resultado é comparado com o gabarito da simulação. Com os dados de
exemplo, o script acha as 16 árvores com erro absoluto médio de cerca de
0,3 cm.

**Desafios para o aluno:**

- Aumente o ruído em `gerar_dados_exemplo.py` e veja quando o método falha.
- Troque o ajuste de Kåsa por um ajuste robusto (RANSAC).
- Meça o diâmetro em outras alturas e estime a conicidade do tronco.

> Nuvens reais de clientes não entram neste repositório. Para praticar com
> dados reais, use bases públicas com licença aberta e cite a fonte.
