# Brazilian E-Commerce Analytics

Projeto de análise de dados desenvolvido a partir do **Brazilian E-Commerce Public Dataset**, disponibilizado no Kaggle.

O objetivo é explorar dados de um cenário real de comércio eletrônico, identificar padrões de comportamento, responder perguntas de negócio e transformar dados transacionais em informações relevantes por meio de Python, SQL e Power BI.

O projeto reúne análise exploratória, preparação de dados, modelagem dimensional, visualização e experimentação com Machine Learning.

## Objetivos do projeto

- Explorar e compreender os dados de um ambiente de comércio eletrônico.
- Identificar padrões de vendas, comportamento dos consumidores, produtos e logística.
- Investigar questões de negócio utilizando Python, Pandas e SQL.
- Construir um modelo dimensional para análises no Power BI.
- Desenvolver dashboards interativos para apresentar os indicadores e resultados.
- Experimentar técnicas de Machine Learning aplicadas aos dados.

---

## 1. Preparação e armazenamento dos dados

Os arquivos originais foram obtidos no Kaggle e processados utilizando Python e Pandas.

Após a análise inicial, foram realizadas transformações e tratamentos necessários para organizar os dados e disponibilizá-los em uma estrutura adequada para consultas e análises.

Os dados tratados foram armazenados no PostgreSQL, em uma camada Silver, utilizando Docker para executar o ambiente do banco de dados.

**Tecnologias:** Python, Pandas, PostgreSQL e Docker.

## 2. Análise exploratória de dados (EDA)

Foram realizadas análises exploratórias utilizando Pandas e Matplotlib para investigar a estrutura dos dados, identificar padrões e compreender melhor o comportamento das operações de comércio eletrônico.

As análises envolveram diferentes aspectos, como:

- Evolução das vendas.
- Comportamento dos consumidores.
- Desempenho de produtos e categorias.
- Distribuição geográfica.
- Pagamentos.
- Entregas e logística.

Os resultados foram utilizados como base para aprofundar as investigações de negócio e orientar o desenvolvimento dos dashboards.

## 3. Perguntas de negócio

Uma das principais frentes do projeto consiste na investigação de perguntas de negócio.

Foram desenvolvidas análises específicas para responder questões utilizando consultas, manipulação de dados e visualizações.

Cada investigação apresenta o problema analisado, a abordagem utilizada, os gráficos e as conclusões obtidas.

**[Acessar as perguntas de negócio e suas análises](./perguntas_negocio/README.md)**

A coleção de análises permanece aberta para novas investigações e perguntas conforme o projeto evolui.

## 4. Modelagem dimensional

A partir dos dados tratados na camada Silver, foi desenvolvido um modelo dimensional baseado em esquema estrela (*Star Schema*).

A estrutura foi organizada em tabelas fato e dimensões, permitindo analisar os dados por diferentes perspectivas e estabelecer relacionamentos adequados para o Power BI.

O modelo dimensional foi utilizado como fonte de dados para os relatórios analíticos.

## 5. Dashboards — Power BI

Foram desenvolvidos quatro dashboards no Power BI, cada um dedicado a uma perspectiva diferente do negócio.

### Visão Geral

Análise dos principais indicadores do comércio eletrônico, incluindo receita, pedidos, consumidores e evolução das vendas.

![Dashboard - Visão Geral](./reports/bi/dashboard_overview.png)

### Geografia

Análise da distribuição geográfica dos resultados, explorando receita e desempenho por estado e região.

![Dashboard - Geografia](./reports/bi/dashboard_geography.png)


### Produtos

Análise do desempenho de categorias e produtos, permitindo identificar os principais resultados e comparar diferentes segmentos.

![Dashboard - Produtos](./reports/bi/dashboard_products.png)

### Logística

Investigação dos indicadores relacionados às entregas, frete e desempenho logístico.

![Dashboard - Logística](./reports/bi/dashboard_logistics.png)

**Tecnologias:** Power BI, DAX e PostgreSQL.

## 6. Machine Learning

Como extensão das análises, foi desenvolvido um primeiro experimento de Machine Learning para investigar a previsão de atrasos nas entregas.

O problema foi estruturado como uma classificação binária, utilizando Regressão Logística e Dummy Classifier como modelo de referência.

A avaliação utilizou separação temporal entre treinamento, validação e teste, além de métricas como precisão, recall, F1-score e ROC-AUC.

O modelo apresentou desempenho preditivo insatisfatório no teste final:

| Métrica | Resultado |
|---|---:|
| Precisão | 3,73% |
| Recall | 23,89% |
| F1-score | 6,46% |
| ROC-AUC | 0,5419 |

O experimento foi concluído e documentado. Os resultados indicaram limitações na capacidade de generalização do modelo, não sendo recomendado para utilização operacional.

**[Consultar relatório técnico do experimento](./ml/reports/order_delay_experiment.md)**

---

## Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Análise e transformação dos dados |
| Pandas | Manipulação e tratamento dos dados |
| Matplotlib | Visualização e análise exploratória |
| SQL | Consultas e análises de negócio |
| PostgreSQL | Armazenamento dos dados tratados |
| Docker | Ambiente do banco de dados |
| Power BI | Dashboards e visualização analítica |
| DAX | Medidas e indicadores |
| Scikit-learn | Experimentos de Machine Learning |
| Git e GitHub | Versionamento e documentação |

## Fonte dos dados

**Brazilian E-Commerce Public Dataset**

Disponível no Kaggle:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

O conjunto de dados contém informações sobre pedidos, clientes, produtos, vendedores, pagamentos, avaliações, itens de pedidos e geolocalização.

Os registros abrangem operações realizadas entre 2016 e 2018.

---

**Projeto desenvolvido como aplicação prática de Análise de Dados, Business Intelligence, SQL e Machine Learning.**