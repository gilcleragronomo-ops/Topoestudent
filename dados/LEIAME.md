# Dados de exemplo

**Todos os arquivos desta pasta são fictícios ou simulados.** Eles existem
só para o estudo. O "Sítio Exemplo" não existe e suas coordenadas foram
inventadas: não representam nenhum imóvel, matrícula, CAR ou certificação.

| Arquivo | O que é |
|---|---|
| `sitio_exemplo_vertices.csv` | 8 vértices de um perímetro fictício de ~61 ha (fuso UTM 21S) |
| `parcela_simulada_nuvem.csv` | Nuvem de pontos simulada de uma parcela de 20 m × 20 m (x, y, z em metros, coordenadas locais) |
| `parcela_simulada_gabarito.csv` | Posição, DAP e altura reais das 16 árvores simuladas |

## `sitio_exemplo_vertices.csv`

| Coluna | Significado |
|---|---|
| `codigo` | código do vértice no padrão "prefixo-tipo-número" (prefixo fictício EXM) |
| `tipo_vertice` | M (marco), P (ponto) ou V (virtual) |
| `tipo_limite` | artificial, natural ou inacessível |
| `descricao` | o que define o limite no campo |
| `latitude`, `longitude` | graus decimais, SIRGAS2000 (sul e oeste negativos) |
| `altitude_elipsoidal_m` | altitude elipsoidal h (m) |
| `sigma_lat_m`, `sigma_lon_m`, `sigma_h_m` | desvios-padrão (m) |

## Recriar

Rode `python scripts/gerar_dados_exemplo.py` (ou a opção 4 do
`INICIAR.bat`). A semente é fixa, então os arquivos saem idênticos.

Licença dos dados: CC BY 4.0 (veja `LICENSE-CONTEUDO.md`).
