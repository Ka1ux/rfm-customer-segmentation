"""Testes de integração: roda o pipeline e valida os resultados RFM."""
import subprocess
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
SCRIPTS = ["src/01_gerar_dados.py", "src/02_rfm.py", "src/03_coorte.py"]


def _run(script):
    r = subprocess.run([PY, script], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0, f"{script} falhou:\n{r.stderr}"


def test_pipeline_roda_sem_erro():
    for s in SCRIPTS:
        _run(s)


def test_transacoes_validas():
    _run("src/01_gerar_dados.py")
    df = pd.read_csv(ROOT / "dados" / "transacoes.csv")
    assert len(df) > 1000
    assert (df["valor"] > 0).all()


def test_rfm_gera_segmentos():
    _run("src/01_gerar_dados.py")
    _run("src/02_rfm.py")
    rfm = pd.read_csv(ROOT / "dados" / "rfm_resultado.csv")
    assert {"R", "F", "M", "segmento"} <= set(rfm.columns)
    assert rfm["R"].between(1, 4).all()
