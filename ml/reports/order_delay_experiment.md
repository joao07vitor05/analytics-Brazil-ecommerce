# Experimento 01 — Previsão de Atraso de Entrega

**Projeto:** Brazilian E-Commerce Analytics  
**Área:** Machine Learning  
**Tipo de problema:** Classificação binária  
**Algoritmo:** Regressão Logística  
**Status:** Experimento concluído — desempenho insatisfatório para uso operacional.

---

## 1. Objetivo

Desenvolver um modelo de Machine Learning capaz de identificar pedidos com risco de atraso na entrega, utilizando informações disponíveis no momento da compra.

O problema foi estruturado como uma classificação binária:

- `0`: pedido entregue dentro do prazo estimado.
- `1`: pedido entregue após o prazo estimado.

O objetivo é investigar se as características dos pedidos permitem identificar antecipadamente aqueles com maior probabilidade de atraso.

## 2. Fonte de dados

O dataset foi construído a partir do Olist Brazilian E-Commerce Public Dataset e armazenado no PostgreSQL.

**Tabela utilizada:** `ml.order_delay_dataset`

- Total de registros: 96.470 pedidos.
- Granularidade: uma linha por pedido.
- Pedidos considerados: pedidos entregues com as datas necessárias para determinar o atraso.

### Distribuição da variável-alvo

| Classificação | Quantidade | Percentual |
|---|---:|---:|
| No prazo | 89.936 | 93,23% |
| Atrasados | 6.534 | 6,77% |
| **Total** | **96.470** | **100%** |

O dataset apresenta desbalanceamento entre as classes, com predominância de pedidos entregues dentro do prazo.

## 3. Variáveis utilizadas

Foram utilizadas informações relacionadas ao momento da compra, características dos produtos, localização do consumidor e pagamento.

### Informações temporais
- Ano da compra.
- Mês da compra.
- Dia da semana.
- Hora da compra.

### Informações geográficas
- Estado do consumidor.

### Características do pedido
- Quantidade total de itens.
- Quantidade de produtos distintos.
- Quantidade de vendedores distintos.
- Valor total dos produtos.
- Valor total do frete.

### Características dos produtos
- Peso médio.
- Comprimento médio.
- Altura média.
- Largura média.

### Informações de pagamento
- Valor total dos pagamentos.
- Maior número de parcelas.
- Quantidade de registros de pagamento.
- Quantidade de tipos de pagamento.
- Indicador de ausência de informações de pagamento.

**Prevenção de vazamento de dados (Data Leakage):**

Datas de envio, aprovação, entrega efetiva, avaliações e informações que dependem do resultado final do pedido não foram utilizadas como variáveis preditoras.

O identificador do pedido foi mantido apenas para rastreabilidade e excluído do treinamento.

## 4. Pré-processamento

O pré-processamento foi implementado utilizando `Scikit-learn`, com integração ao modelo por meio de um `Pipeline`.

### Variáveis numéricas
- Imputação de valores ausentes pela mediana.
- Padronização utilizando `StandardScaler`.

### Variáveis categóricas
- Imputação de valores ausentes pela categoria mais frequente.
- Codificação utilizando `OneHotEncoder`.
- Tratamento de categorias desconhecidas com `handle_unknown="ignore"`.

O pré-processamento foi ajustado exclusivamente com os dados de treinamento, evitando que informações da validação e do teste influenciassem o processo de aprendizagem.

## 5. Estratégia de treinamento e validação

Foi utilizada uma separação temporal, respeitando a ordem cronológica das compras.

O objetivo foi simular um cenário em que o modelo aprende com pedidos anteriores e realiza previsões sobre pedidos futuros.

### Separação principal

| Conjunto | Registros | Percentual |
|---|---:|---:|
| Treinamento | 77.176 | 80% |
| Teste final | 19.294 | 20% |

O conjunto de teste permaneceu isolado durante a seleção do threshold.

### Separação para validação

Os dados de treinamento foram novamente divididos temporalmente:

| Conjunto | Registros |
|---|---:|
| Subtreinamento | 61.740 |
| Validação | 15.436 |

A validação foi utilizada para comparar diferentes thresholds de classificação.

## 6. Modelos desenvolvidos

Foram utilizados dois modelos.

### Dummy Classifier

Modelo de referência configurado com `strategy="most_frequent"`.

Sua função foi estabelecer uma referência simples de desempenho, prevendo sempre a classe majoritária.

### Regressão Logística

Modelo principal implementado com `LogisticRegression`, utilizando:

- `max_iter=1000`
- `random_state=42`
- `class_weight=None`

O parâmetro `class_weight` foi mantido sem balanceamento após os experimentos com pesos balanceados apresentarem excesso de classificações positivas.

### Seleção do threshold

Foram avaliados thresholds entre 0,10 e 0,80.

O threshold de 0,20 apresentou o melhor F1-score na validação:

| Métrica | Resultado |
|---|---:|
| Precisão | 11,85% |
| Recall | 53,49% |
| F1-score | 19,40% |

Esse threshold foi selecionado para a avaliação final.

## 7. Resultados no teste final

### Dummy Classifier

| Métrica | Resultado |
|---|---:|
| Acurácia | 96,51% |
| Precisão | 0,00% |
| Recall | 0,00% |
| F1-score | 0,00% |
| ROC-AUC | 0,5000 |

Apesar da acurácia elevada, o Dummy Classifier não identificou nenhum pedido atrasado.

Esse resultado demonstra por que a acurácia isolada não é suficiente para avaliar problemas com classes desbalanceadas.

### Regressão Logística

| Métrica | Resultado |
|---|---:|
| Acurácia | 75,83% |
| Precisão | 3,73% |
| Recall | 23,89% |
| F1-score | 6,46% |
| ROC-AUC | 0,5419 |

### Matriz de confusão

| | Previsto no prazo | Previsto atrasado |
|---|---:|---:|
| Real no prazo | 14.469 | 4.151 |
| Real atrasado | 513 | 161 |

O modelo identificou corretamente 161 dos 674 pedidos atrasados.

Entretanto, produziu 4.151 falsos positivos.

Isso significa que apenas 3,73% dos pedidos classificados como atrasados realmente estavam atrasados.

## 8. Análise temporal do desempenho

O desempenho também foi analisado separadamente por mês no conjunto de teste.

| Mês | Pedidos | Atrasos reais | Precisão | Recall | F1-score |
|---|---:|---:|---:|---:|---:|
| Maio/2018 | 691 | 2 | 1,43% | 100,00% | 2,82% |
| Junho/2018 | 6.096 | 71 | 2,95% | 53,52% | 5,59% |
| Julho/2018 | 6.156 | 208 | 4,16% | 30,29% | 7,32% |
| Agosto/2018 | 6.351 | 393 | 4,23% | 14,76% | 6,58% |

Observou-se uma mudança significativa na proporção de pedidos atrasados ao longo do período.

A taxa real de atraso passou de 0,29% em maio para 6,19% em agosto.

Paralelamente, o recall diminuiu de 100% para 14,76%.

Esse comportamento indica instabilidade temporal no desempenho do modelo. Entretanto, os resultados não permitem determinar isoladamente a causa dessa mudança.

## 9. Conclusão

O experimento demonstrou que a Regressão Logística, utilizando as variáveis selecionadas, não conseguiu identificar pedidos atrasados com confiabilidade suficiente.

Embora o modelo tenha apresentado algum poder de identificação durante a validação, seu desempenho caiu consideravelmente no teste final.

O ROC-AUC de 0,5419 indica capacidade limitada de distinção entre pedidos atrasados e não atrasados.

Além disso, a precisão de 3,73% demonstra um volume excessivo de falsos positivos, tornando o modelo inadequado para utilização operacional.

### Principais aprendizados

- Importância da separação temporal em problemas de previsão.
- Tratamento de dados numéricos e categóricos.
- Utilização de pipelines de pré-processamento.
- Impacto do desbalanceamento entre classes.
- Diferença entre acurácia, precisão, recall, F1-score e ROC-AUC.
- Importância da seleção de threshold.
- Necessidade de avaliar a generalização em períodos futuros.
- Identificação de limitações na capacidade preditiva de um modelo.

### Próximas possibilidades de investigação

- Engenharia de atributos relacionados à logística e localização.
- Investigação de mudanças temporais na distribuição dos dados.
- Testes com algoritmos baseados em árvores.
- Avaliação de estratégias alternativas para lidar com o desbalanceamento.

**Status final:** primeiro experimento de Machine Learning concluído. Modelo não aprovado para uso operacional devido ao desempenho preditivo insatisfatório.

---

## 10. Tecnologias utilizadas

- Python
- Pandas
- Scikit-learn
- SQLAlchemy
- PostgreSQL
- Docker
