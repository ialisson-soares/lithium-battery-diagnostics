"""Utilitarios comuns: leitura dos .mat (somente leitura) e helpers."""
import numpy as np, scipy.io as sio, os
UPLOADS = "/mnt/user-data/uploads"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(BASE, "dados_processados")
FIGS = os.path.join(BASE, "figuras")
CELLS = ["B0005", "B0006", "B0007", "B0018"]

def load_cell(name):
    """Carrega o .mat sem alterar o arquivo. Retorna (nome_variavel_raiz, array de ciclos)."""
    m = sio.loadmat(os.path.join(UPLOADS, f"{name}.mat"), simplify_cells=False)
    keys = [k for k in m if not k.startswith("__")]
    root = m[keys[0]]
    cyc = root["cycle"][0, 0][0]   # array (1,N) de structs
    return keys[0], root, cyc
