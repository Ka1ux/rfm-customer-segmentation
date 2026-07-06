"""
Segmentação RFM: classifica clientes por Recência, Frequência e valor Monetário.
Gera scores 1-4 em cada dimensão e agrupa em segmentos de negócio.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path

sns.set_theme(style="whitegrid")
BASE = Path(__file__).resolve().parent.parent
IMG = BASE / "imagens"; IMG.mkdir(exist_ok=True)
DATA = BASE / "dados"

def segmentar(r, f, m):
    if r >= 3 and f >= 3:
        return "Campeões"
    if r >= 3 and f < 3:
        return "Novos / Promissores"
    if r < 3 and f >= 3:
        return "Em risco"
    if r <= 2 and f <= 2 and m <= 2:
        return "Hibernando"
    return "Precisam atenção"

def main():
    df = pd.read_csv(DATA / "transacoes.csv", parse_dates=["data"])
    ref = df["data"].max() + pd.Timedelta(days=1)

    rfm = df.groupby("id_cliente").agg(
        recencia=("data", lambda x: (ref - x.max()).days),
        frequencia=("data", "count"),
        monetario=("valor", "sum"),
    ).reset_index()

    rfm["R"] = pd.qcut(rfm["recencia"], 4, labels=[4, 3, 2, 1]).astype(int)
    rfm["F"] = pd.qcut(rfm["frequencia"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
    rfm["M"] = pd.qcut(rfm["monetario"], 4, labels=[1, 2, 3, 4]).astype(int)
    rfm["segmento"] = rfm.apply(lambda x: segmentar(x.R, x.F, x.M), axis=1)

    resumo = rfm.groupby("segmento").agg(
        clientes=("id_cliente", "count"),
        recencia_media=("recencia", "mean"),
        freq_media=("frequencia", "mean"),
        valor_medio=("monetario", "mean"),
    ).round(1).sort_values("clientes", ascending=False)
    print(resumo.to_string())

    rfm.to_csv(DATA / "rfm_resultado.csv", index=False)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    seg = rfm["segmento"].value_counts()
    sns.barplot(x=seg.values, y=seg.index, ax=ax, palette="flare")
    ax.set(title="Clientes por segmento RFM", xlabel="Nº de clientes")
    for i, v in enumerate(seg.values):
        ax.text(v + 5, i, str(v), va="center")
    fig.tight_layout(); fig.savefig(IMG / "segmentos_rfm.png", dpi=110); plt.close(fig)
    print(f"\nGráfico salvo em {IMG}")

if __name__ == "__main__":
    main()
