"""Análise de coorte: retenção mensal de clientes por mês de aquisição."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd
from pathlib import Path

sns.set_theme(style="white")
BASE = Path(__file__).resolve().parent.parent
IMG = BASE / "imagens"; IMG.mkdir(exist_ok=True)

def main():
    df = pd.read_csv(BASE / "dados" / "transacoes.csv", parse_dates=["data"])
    df["mes"] = df["data"].dt.to_period("M")
    df["coorte"] = df.groupby("id_cliente")["mes"].transform("min")

    df["indice_coorte"] = (
        (df["mes"].dt.year - df["coorte"].dt.year) * 12
        + (df["mes"].dt.month - df["coorte"].dt.month)
    )

    tabela = df.groupby(["coorte", "indice_coorte"])["id_cliente"].nunique().unstack()
    base = tabela.iloc[:, 0]
    retencao = tabela.divide(base, axis=0) * 100

    retencao = retencao.iloc[:, :9]
    retencao.index = retencao.index.astype(str)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.heatmap(retencao, annot=True, fmt=".0f", cmap="YlGnBu", ax=ax,
                cbar_kws={"label": "% retido"})
    ax.set(title="Retenção por coorte (%) — mês 0 = aquisição",
           xlabel="Meses desde a aquisição", ylabel="Coorte (mês de entrada)")
    fig.tight_layout(); fig.savefig(IMG / "coorte_retencao.png", dpi=110); plt.close(fig)

    m1 = retencao.iloc[:, 1].mean()
    m3 = retencao.iloc[:, 3].mean() if retencao.shape[1] > 3 else float("nan")
    print(f"Retenção média no mês 1: {m1:.1f}%")
    print(f"Retenção média no mês 3: {m3:.1f}%")
    print(f"Heatmap salvo em {IMG}")

if __name__ == "__main__":
    main()
