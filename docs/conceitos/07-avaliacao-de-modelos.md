# Avaliação de Modelos

O que é: depois de treinar um modelo, como saber se ele é realmente bom — e não só "parece bom" no primeiro teste.

## Classificação

### Acurácia

% de acertos no total. Métrica mais simples, mas **engana quando as classes são desbalanceadas** (ver [`06-preparacao-para-modelos.md`](06-preparacao-para-modelos.md)) — um modelo que sempre chuta a classe majoritária pode ter acurácia alta sem ter aprendido nada de fato.

### Precision

De tudo que o modelo disse "é a classe X", quantos % realmente eram. Importa mais quando o custo de um **falso positivo** é alto (ex.: marcar um e-mail legítimo como spam).

### Recall

De tudo que realmente era a classe X, quantos % o modelo conseguiu identificar. Importa mais quando o custo de um **falso negativo** é alto (ex.: não detectar uma doença que a pessoa realmente tem).

### F1-score

Combina precision e recall num só número — útil quando os dois importam e você quer um resumo só.

### Matriz de confusão

Tabela mostrando acertos e erros por classe — ajuda a ver **onde** o modelo erra (ex.: confunde a espécie A com a B, mas nunca com a C), não só o quanto ele erra no total.

### Curva ROC / AUC

Mede a capacidade do modelo separar as classes em diferentes limiares de decisão (mais avançado, mais usado em classificação binária).

```python
from sklearn.metrics import classification_report, confusion_matrix
print(classification_report(y_test, y_pred))
confusion_matrix(y_test, y_pred)
```

- [ ] Sei explicar a diferença entre precision e recall com um exemplo próprio.
- [ ] Sei ler uma matriz de confusão.

## Regressão

### MAE (erro absoluto médio)

Média do quanto o modelo erra, em valor absoluto (sem considerar se errou pra mais ou pra menos).

### RMSE (raiz do erro quadrático médio)

Parecido com MAE, mas eleva os erros ao quadrado antes de tirar a média (e depois tira a raiz) — isso penaliza mais os erros grandes do que o MAE.

### R²

O quanto o modelo explica da variação total dos dados (0 a 1, quanto maior melhor — 1 significa que o modelo explica perfeitamente).

- [ ] Sei quando usar MAE vs RMSE (RMSE penaliza mais erros grandes).

## Generalização

### Overfitting / underfitting

- **Overfitting**: o modelo "decorou" os dados de treino (incluindo o ruído), e por isso erra bastante em dados novos.
- **Underfitting**: o modelo é simples demais e erra tanto no treino quanto em dados novos.

### Viés vs variância (bias-variance tradeoff)

A tensão por trás do overfitting/underfitting: um modelo simples tende a ter mais **viés** (erra de forma sistemática, "não é sofisticado o bastante"); um modelo complexo tende a ter mais **variância** (é sensível demais aos dados de treino específicos, generaliza mal).

### Cross-validation

Em vez de testar o modelo com um único split treino/teste, testa em vários pedaços diferentes dos dados (ex.: 5 divisões diferentes) e tira a média — dá muito mais confiança no resultado do que um único teste, que pode ter sido "sorte".

- [ ] Sei explicar overfitting com um exemplo próprio (não só a definição).
- [ ] Sei quando/por que usar cross-validation em vez de um único split.

---

Próximo passo (opcional, mais avançado): [`08-inferencia-estatistica.md`](08-inferencia-estatistica.md).
