"""Gera transações de clientes para análise RFM e de coorte de retenção."""
import numpy as np
import pandas as pd
from pathlib import Path

RNG = np.random.default_rng(99)
N_CLIENTES = 3000
BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "dados"; DATA.mkdir(exist_ok=True)
INICIO = pd.Timestamp("2023-01-01")
FIM = pd.Timestamp("2024-12-31")

def gerar():
    linhas = []
    for cid in range(1, N_CLIENTES + 1):

        entrada = INICIO + pd.Timedelta(days=int(RNG.integers(0, 500)))
        n_compras = RNG.poisson(3) + 1
        engajamento = RNG.random()
        for _ in range(n_compras):
            dias = int(RNG.exponential(60 * (1 + engajamento)))
            data = entrada + pd.Timedelta(days=dias)
            if data > FIM:
                continue
            valor = round(float(RNG.gamma(3, 60)), 2)
            linhas.append((cid, data.date(), valor))

    df = pd.DataFrame(linhas, columns=["id_cliente", "data", "valor"])
    df.to_csv(DATA / "transacoes.csv", index=False)
    print(f"Gerado: {len(df)} transações de {df['id_cliente'].nunique()} clientes")
    print(f"Período: {df['data'].min()} a {df['data'].max()}")
    return df

if __name__ == "__main__":
    gerar()
