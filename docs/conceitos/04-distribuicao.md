# Formato da Distribuição

O que é: além de resumir os dados em números ([`03-estatistica-descritiva.md`](03-estatistica-descritiva.md)), vale entender o **formato geral** de como os valores de uma coluna se distribuem — isso direciona decisões técnicas mais à frente (ex.: se uma variável precisa de transformação antes de entrar num modelo).

## Histograma

Gráfico de barras que mostra quantas vezes cada faixa de valor aparece. É a primeira ferramenta pra "ver" os dados em vez de só ler números — muitas vezes um problema (ex.: duas populações misturadas, ou uma cauda longa) só fica óbvio no gráfico.

```python
df["coluna"].hist(bins=15)
```

- [ ] Sei gerar e ler um histograma.

## Distribuição normal (curva do sino)

Formato simétrico muito comum na natureza e em dados medidos (altura, peso, erros de medição). Vários métodos estatísticos clássicos (ex.: alguns testes de hipótese) assumem que os dados seguem esse formato — vale saber reconhecer quando essa suposição é violada, porque isso muda qual técnica é apropriada usar.

- [ ] Reconheço visualmente (no histograma) se uma distribuição se parece com uma normal ou não.

## Assimetria (skewness)

Mede se a distribuição está "puxada" pra um lado (uma cauda mais longa de um lado que do outro), em vez de simétrica. Valores bem positivos ou negativos indicam assimetria forte. Distribuições muito assimétricas podem prejudicar certos modelos (ex.: regressão linear) e às vezes se beneficiam de uma transformação (ex.: aplicar logaritmo) antes de treinar.

```python
df["coluna"].skew()
```

- [ ] Sei calcular skewness e decidir se uma variável "merece" uma transformação.

## Curtose (kurtosis)

Mede o quão "afunilada" (pico alto, caudas pesadas) ou "achatada" é a distribuição comparada à normal. Menos crítico no dia a dia do que skewness, mas bom conhecer o termo — aparece bastante em textos sobre estatística.

- [ ] Sei que esse conceito existe e o que ele mede, mesmo sem usar no dia a dia ainda.

---

Próximo passo: [`05-relacao-entre-variaveis.md`](05-relacao-entre-variaveis.md).
