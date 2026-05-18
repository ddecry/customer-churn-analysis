# Modelo de Churn de Clientes SaaS

Este projeto aborda um problema recorrente em empresas de assinatura: identificar clientes com maior probabilidade de cancelamento antes que o churn aconteça. A análise combina variáveis de comportamento, suporte, pagamento e satisfação para criar um score de risco e apoiar ações de retenção.

## Contexto

Em negócios SaaS, retenção costuma ter impacto direto na receita recorrente. Um cliente com baixa frequência de uso, muitos chamados recentes, atrasos de pagamento ou NPS baixo pode indicar risco de cancelamento.

O objetivo do projeto é construir uma abordagem analítica que ajude o time de negócio a responder:

- Quais clientes devem ser priorizados em ações de retenção?
- Quais sinais estão mais associados ao cancelamento?
- Qual é o desempenho do modelo ao identificar clientes em risco?

## Base de Dados

A base `customers.csv` possui 2.200 clientes e inclui variáveis como plano contratado, origem de aquisição, tempo de relacionamento, mensalidade, chamados de suporte, dias de login, atrasos de pagamento, NPS e status de churn.

Os dados foram estruturados para representar padrões comuns de uma operação SaaS, preservando um cenário controlado e sem uso de dados sensíveis.

## Metodologia

Foi criado um score de risco baseado em sinais comportamentais e operacionais. Clientes com maior pontuação são classificados como mais propensos ao cancelamento.

As principais variáveis consideradas foram:

- Baixo engajamento nos últimos 30 dias.
- NPS reduzido.
- Alto volume de chamados de suporte.
- Histórico de atrasos de pagamento.
- Tipo de plano contratado.
- Tempo de relacionamento com a empresa.

O desempenho foi avaliado com matriz de confusão, precision e recall. Como o objetivo do problema é retenção, o recall recebeu atenção especial, pois deixar de identificar clientes que realmente cancelariam pode representar perda de receita.

## Resultados

- Clientes analisados: 2.200.
- Taxa de churn da base: 30,8%.
- Precision: 50,8%.
- Recall: 85,8%.
- Verdadeiros positivos: 582 clientes.
- Falsos negativos: 96 clientes.

## Principais Insights

O modelo conseguiu identificar a maior parte dos clientes que cancelariam, priorizando uma estratégia mais preventiva. A combinação de baixo uso, NPS baixo e problemas de pagamento apareceu como um sinal relevante de risco.

Na prática, a lista de clientes com maior score poderia ser usada por times de Customer Success para ações como contato proativo, revisão de plano, atendimento personalizado ou oferta de suporte adicional.

## Arquivos do Projeto

- `data/customers.csv`: base de clientes.
- `scripts/modelo_churn.py`: cálculo do score e avaliação do modelo.
- `reports/relatorio_churn.html`: relatório executivo com métricas e recomendações.

## Competências Aplicadas

Python, classificação, métricas de modelo, matriz de confusão, análise de retenção, priorização de clientes e interpretação de resultados para negócio.
