# GRAFO RASTREABILIDADE DE REQUISITOS

## Objetivo

<div style="text-align: justify;">
Exemplo educacional de como usar <strong>GRAFOS</strong> para rastreabilidade de requisitos e facilitar a análise de impacto quando alterações precisarem ser feitas. Isso está diretamente inspirado no artigo base, que argumenta que o objetivo de modelar esses relacionamentos é entender o <i>"efeito dominó"</i> que a mudança em um requisito causa nos demais e nos artefatos de código.
</div>

## Exemplo

<img src="https://github.com/user-attachments/assets/66326337-2581-4d82-b5c4-40a8a6af9a57" alt="Mapa de Rastreabilidade de Requisitos">

---

## Como funciona

O sistema lê um arquivo `.csv` contendo conexões entre requisitos funcionais (`RF`) e não funcionais (`NF`) e gera automaticamente um **grafo direcionado**, representando as relações de dependência entre eles.

Essas conexões ajudam a responder perguntas como:

- Quais requisitos serão impactados se um requisito mudar?
- Quais requisitos possuem mais dependências?
- Quais requisitos são mais críticos para manutenção?

Exemplo de conexão no arquivo CSV:

```csv
[RF01],[RF04]
[RF04],[NF02]
[RF01],[NF03]
```

Nesse exemplo:

- `RF01 → RF04`
- `RF04 → NF02`
- `RF01 → NF03`

Ou seja, alterações em `RF01` podem afetar indiretamente outros requisitos conectados.

---

## Estrutura do Projeto

```txt
GRAFO/
│── conexoes.csv            # Relações entre requisitos
│── grafo_requisitos.png    # Imagem do grafo gerado
│── main.py                 # Script principal
│── README.md               # Documentação do projeto
```

---

## Tecnologias utilizadas

Este projeto foi desenvolvido em **Python** utilizando:

- **NetworkX** → criação e manipulação de grafos
- **Matplotlib** → renderização do grafo em imagem
- **CSV (biblioteca nativa)** → leitura das conexões

Instale as dependências com:

```bash
pip install networkx matplotlib
```

---

## Código

O arquivo `main.py` é responsável por:

1. Ler as conexões do arquivo `conexoes.csv`
2. Criar um **grafo direcionado**
3. Definir layout e estilo visual dos nós e arestas
4. Gerar uma imagem `.png` automaticamente

### Código principal

```python
import csv
import networkx as nx
import matplotlib.pyplot as plt

def gerar_imagem_grafo(caminho_csv, caminho_imagem):
    """
    Lê o arquivo CSV, cria o grafo com o estilo visual específico
    e exporta o resultado como uma imagem PNG.
    """

    G = nx.DiGraph()

    try:
        with open(caminho_csv, mode='r', encoding='utf-8') as file:
            leitor_csv = csv.reader(file)

            for linha in leitor_csv:
                if len(linha) >= 2:
                    orig = linha[0].strip().strip('[]')
                    dest = linha[1].strip().strip('[]')

                    if orig and dest:
                        G.add_edge(orig, dest)

    except FileNotFoundError:
        print(f"Erro: O arquivo '{caminho_csv}' não foi encontrado.")
        return
    except Exception as e:
        print(f"Ocorreu um erro ao ler o CSV: {e}")
        return

    plt.figure(figsize=(14, 10))

    pos = nx.spring_layout(G, k=1.0, seed=42)

    nx.draw_networkx_edges(
        G,
        pos,
        edge_color='#5A729A',
        width=1.2,
        arrowsize=15,
        arrowstyle='-|>'
    )

    nx.draw_networkx_labels(
        G,
        pos,
        font_size=10,
        font_weight="bold",
        font_family="sans-serif",
        bbox=dict(
            facecolor='#66FF66',
            edgecolor='gray',
            boxstyle='square,pad=0.4',
            linewidth=0.5
        )
    )

    plt.axis('off')

    print("Gerando a imagem, aguarde...")
    plt.savefig(caminho_imagem, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"Sucesso! Imagem salva como '{caminho_imagem}'.")

if __name__ == "__main__":
    arquivo_dados = 'conexoes.csv'
    arquivo_saida = 'grafo_requisitos.png'

    gerar_imagem_grafo(arquivo_dados, arquivo_saida)
```

---

## Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/grafo-rastreabilidade.git
```

### 2. Entre na pasta do projeto

```bash
cd grafo-rastreabilidade
```

### 3. Instale as dependências

```bash
pip install networkx matplotlib
```

### 4. Execute o script

```bash
python main.py
```

Após a execução, será criada a imagem:

```txt
grafo_requisitos.png
```

---

## Exemplo de saída

A execução gera automaticamente um grafo semelhante a este:

- Nós representam **requisitos**
- Setas representam **dependências**
- O sentido da seta indica propagação de impacto

Exemplo:

```txt
RF01 ─────► RF04 ─────► NF02
   │
   └──────────────► NF03
```

Se `RF01` mudar, isso pode impactar `RF04`, `NF02` e `NF03`.

---

## Benefícios do uso de grafos na Engenharia de Requisitos

O uso de grafos permite:

✔ Melhor visualização da rastreabilidade  
✔ Identificação de requisitos críticos  
✔ Redução de impacto inesperado em mudanças  
✔ Apoio à manutenção de software  
✔ Entendimento das dependências entre módulos

Essa abordagem é especialmente útil em projetos médios e grandes, onde a manutenção manual da rastreabilidade tende a ser complexa.

---

## Referência Teórica

Este projeto foi inspirado no artigo:

**"Geração Automática de um Grafo de Requisitos a partir do Código da Aplicação"**  
Marcelo M. Vieira, Fabio Tirelo, Humberto T. Marques Neto.

O artigo propõe a criação automática de grafos de requisitos para análise de impacto e rastreabilidade entre requisitos de software.

---

## Licença

Projeto desenvolvido para fins **educacionais e acadêmicos**.