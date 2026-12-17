# Topoestudent · Topografia e Geo para Iniciantes

Material aberto, em português, para quem está começando em **topografia,
georreferenciamento de imóveis rurais, CAR e nuvem de pontos**. Pensado para
estudantes de graduação em Agronomia, Engenharia Florestal, Engenharia
Ambiental, Engenharia Agrícola e cursos técnicos em Agrimensura.

Cada módulo tem aulas curtas em texto, exercícios e, quando faz sentido, um
script em Python que você roda no seu computador com dados de exemplo.

> **Aviso.** Este material é didático. Ele não substitui as normas e os
> manuais oficiais (INCRA, IBGE, Serviço Florestal Brasileiro, órgãos
> estaduais), que mudam com o tempo. Sempre confira a versão vigente na fonte.

## Módulos

| Nº | Módulo | Situação |
|---|---|---|
| 01 | [Fundamentos: sistemas de referência, SIRGAS2000 e UTM](modulos/01-fundamentos/) | 2 aulas prontas |
| 02 | [GNSS e levantamento de campo](modulos/02-gnss-e-levantamento/) | roteiro |
| 03 | [Georreferenciamento de imóveis rurais (INCRA/SIGEF)](modulos/03-georreferenciamento-incra/) | roteiro + script |
| 04 | [Cadastro Ambiental Rural (CAR)](modulos/04-car/) | roteiro |
| 05 | [Nuvem de pontos: do scanner ao DAP](modulos/05-nuvem-de-pontos/) | roteiro + script |

A ordem importa: cada módulo usa o que veio antes.

## Como usar

**Só ler:** abra a pasta `modulos/` e siga a ordem. O GitHub mostra os
textos formatados direto no navegador.

**Rodar os scripts no Windows:**

1. Instale o [Python 3](https://www.python.org/downloads/) (marque a opção
   *Add python.exe to PATH* na instalação).
2. Baixe este repositório (botão verde **Code** → **Download ZIP**) e
   descompacte.
3. Dê dois cliques em **`INICIAR.bat`**. Na primeira vez ele prepara um
   ambiente Python só para o curso (pasta `.venv`) e instala o `numpy`.
4. Escolha o exercício no menu.

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/01_converter_utm.py
```

## Scripts

| Script | O que faz | Módulo |
|---|---|---|
| `scripts/01_converter_utm.py` | Converte coordenadas geodésicas SIRGAS2000 para UTM e volta | 01 |
| `scripts/02_area_utm_vs_sgl.py` | Confere a precisão dos vértices e compara a área no UTM e no SGL | 03 |
| `scripts/03_dap_nuvem_de_pontos.py` | Encontra troncos numa nuvem de pontos e mede o DAP | 05 |
| `scripts/gerar_dados_exemplo.py` | Recria os dados de exemplo | — |
| `scripts/geo_utils.py` | Funções de geodésia escritas para serem lidas | — |

O `geo_utils.py` usa só Python puro. As conversões UTM foram conferidas
contra a biblioteca PROJ (pyproj): diferença menor que 1 mm no território
brasileiro.

## Dados de exemplo

Todos os dados da pasta [`dados/`](dados/) são **fictícios ou simulados**.
O "Sítio Exemplo" não existe, e suas coordenadas não representam nenhum
imóvel real. Veja [`dados/LEIAME.md`](dados/LEIAME.md).

## Licença

- **Textos, figuras e dados:** [Creative Commons Atribuição 4.0 (CC BY 4.0)](LICENSE-CONTEUDO.md).
  Pode copiar, adaptar e usar em aula, inclusive comercialmente, desde que
  cite a fonte.
- **Código (`scripts/`, `INICIAR.bat`):** [MIT](LICENSE). Licença curta e
  permissiva, a mais usada para código didático.

## Como contribuir

Achou um erro ou quer sugerir uma aula? Abra uma *issue* ou um *pull request*.
Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Autor

[seu nome], [formação]. Contato: [seu e-mail ou perfil].
