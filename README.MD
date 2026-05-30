# GRAFO DE RASTREABILIDADE DE REQUISITOS

## Objetivo

<div style="text-align: justify;">
Este projeto apresenta um exemplo educacional e simplificado de utilização de <strong>grafos</strong> para representar a rastreabilidade entre requisitos de software e auxiliar na visualização de possíveis impactos de mudanças.

A proposta é <strong>inspirada</strong> no artigo <i>"Geração Automática de um Grafo de Requisitos a partir do Código da Aplicação"</i>, porém implementa uma versão simplificada do conceito: as relações entre requisitos são previamente definidas em um arquivo CSV e convertidas em um grafo direcionado para fins de análise visual.

O objetivo é demonstrar como dependências entre requisitos podem ser representadas graficamente, facilitando a compreensão de relacionamentos e possíveis efeitos de alterações no sistema.

</div>

## Limitações do Projeto

Este projeto representa uma **simplificação do método apresentado no artigo de referência**.

Na proposta original, os relacionamentos entre requisitos são gerados automaticamente a partir:

1. Das dependências entre módulos do sistema;
2. Do mapeamento entre módulos e requisitos;
3. Da análise de impacto propagada pelas dependências.

Nesta implementação, as relações entre requisitos são informadas manualmente por meio do arquivo `conexoes.csv`, sendo o foco principal a **visualização do grafo de rastreabilidade**, e não a geração automática dos relacionamentos.

Dessa forma, o projeto auxilia na interpretação visual de possíveis dependências entre requisitos, mas não realiza análise automática de impacto ou extração de relacionamentos a partir do código-fonte.

## Exemplo

<img src="https://github.com/user-attachments/assets/66326337-2581-4d82-b5c4-40a8a6af9a57" alt="Mapa de Rastreabilidade de Requisitos">

---

## Como funciona

O sistema lê um arquivo `.csv` contendo conexões entre requisitos funcionais (`RF`) e não funcionais (`NF`) e gera automaticamente um **grafo direcionado**, representando as relações de dependência entre eles.

Essas conexões auxiliam na visualização de possíveis relações de impacto, ajudando a refletir sobre perguntas como:

- Quais requisitos serão impactados se um requisito mudar?
- Quais requisitos possuem mais dependências?
- Quais requisitos são mais críticos para manutenção?

## Formato do arquivo `conexoes.csv`

O arquivo deve conter duas colunas representando uma relação entre requisitos:

```csv
[ORIGEM],[DESTINO]
```

Exemplo:

```csv
[RF01],[RF04]
[RF04],[NF02]
[RF01],[NF03]
```

Onde:

* `RF` = Requisito Funcional
* `NF` = Requisito Não Funcional

Cada linha representa uma dependência direcionada entre requisitos.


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

Se `RF01` sofrer alterações, os requisitos conectados (`RF04`, `NF02` e `NF03`) podem demandar análise ou revisão, dependendo da natureza da dependência representada.


---

## Benefícios do uso de grafos na Engenharia de Requisitos

O uso de grafos permite:

✔ Melhor visualização da rastreabilidade  
✔ Identificação de requisitos críticos  
✔ Redução de impacto inesperado em mudanças  
✔ Apoio à manutenção de software  
✔ Entendimento das dependências entre requisitos


Essa abordagem é especialmente útil em projetos médios e grandes, onde a manutenção manual da rastreabilidade tende a ser complexa.

---

## Referência Teórica

Este projeto foi inspirado no artigo:

**"Geração Automática de um Grafo de Requisitos a partir do Código da Aplicação"**  
Marcelo M. Vieira, Fabio Tirelo, Humberto T. Marques Neto.

O artigo propõe a criação automática de grafos de requisitos para análise de impacto e rastreabilidade entre requisitos de software.

---