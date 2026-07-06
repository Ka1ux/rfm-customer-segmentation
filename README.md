# 🎯 Segmentação RFM + Análise de Coorte

![CI](https://github.com/Ka1ux/rfm-customer-segmentation/actions/workflows/ci.yml/badge.svg) ![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white) ![seaborn](https://img.shields.io/badge/seaborn-4C72B0) ![License](https://img.shields.io/badge/License-MIT-green)

Projeto de **Análise de Dados** voltado a marketing: segmenta a base de clientes
pelo modelo **RFM** (Recência, Frequência, valor Monetário) e mede a **retenção
por coorte** ao longo do tempo.

> Vaga alvo: **Analista de Dados Júnior**

## 🎯 Objetivo
Ajudar o time de marketing/CRM a saber **para quem falar e como**: quem são os
clientes campeões, quem está em risco de abandono, e quanto da base retorna mês
a mês depois da primeira compra.

## 🧰 Stack
`Python` · `pandas` · `matplotlib` · `seaborn`

## 📁 Estrutura
```
4-rfm-marketing/
├── src/
│   ├── 01_gerar_dados.py  # transações sintéticas de clientes
│   ├── 02_rfm.py          # scores RFM + segmentação de negócio
│   └── 03_coorte.py       # retenção mensal por coorte (heatmap)
├── dados/
├── imagens/
└── requirements.txt
```

## ▶️ Como rodar
```bash
pip install -r requirements.txt
python src/01_gerar_dados.py
python src/02_rfm.py
python src/03_coorte.py
```

## 🔎 Metodologia
- **RFM:** cada cliente recebe nota 1–4 em Recência, Frequência e valor Monetário
  (via quartis), e é agrupado em segmentos acionáveis: *Campeões*, *Em risco*,
  *Novos/Promissores*, *Hibernando*, *Precisam atenção*.
- **Coorte:** clientes são agrupados pelo mês da primeira compra e acompanhamos
  quantos % voltam a comprar nos meses seguintes.

## 📊 Principais achados
- ~800 **Campeões** concentram o maior valor médio por cliente (R$ ~955).
- Segmento **Em risco** tem alto valor histórico mas baixa recência → alvo de
  campanhas de reativação.
- **Retenção:** ~50% no mês 1 e ~30% no mês 3 — queda típica que orienta ações
  de engajamento no início do ciclo.

## 🖼️ Resultados visuais

![](imagens/segmentos_rfm.png)

![](imagens/coorte_retencao.png)

## 💡 Próximos passos
- Ligar cada segmento a uma ação de CRM (e-mail, cupom, push).
- Previsão de LTV (valor do tempo de vida do cliente).

## 📓 Notebook

Versão em Jupyter Notebook (já executada, com saídas e gráficos): [`notebook.ipynb`](notebook.ipynb).

## 🧠 Habilidades demonstradas

- **Segmentação de clientes** com modelo RFM
- **Análise de coorte** e retenção
- Agregações e transformações com pandas
- Visualização (heatmap, gráficos de barras)

---

### 👤 Autor
**Kauã Barroso** — Estudante de Engenharia de Computação, focado em Dados e IA.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kau%C3%A3barroso/)
