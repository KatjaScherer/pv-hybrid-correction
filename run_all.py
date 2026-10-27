"""
Run the complete pipeline: execute notebooks 01-08 in order.

The notebooks in notebooks/ are left unchanged (without outputs). Executed copies,
including all printed output, are written to results/executed_notebooks/.

Usage
-----
    python run_all.py                 # all notebooks
    python run_all.py 05 06 07        # selected notebooks (by number prefix)

The ERA5-Land download in notebook 04 can take hours to days (see README).
Notebooks can also be run one by one in JupyterLab; each reads its inputs from
data/ and writes its outputs there.
"""
import sys
import time
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
NB_DIR = ROOT / "notebooks"
OUT_DIR = ROOT / "results" / "executed_notebooks"

NOTEBOOKS = [
    "01_mastr_cleaning.ipynb",
    "02_eeg_cleaning.ipynb",
    "03_sample_and_panel.ipynb",
    "04_weather_data.ipynb",
    "05_physical_model.ipynb",
    "06_hybrid_preparation.ipynb",
    "07_hybrid_models.ipynb",
    "08_robustness.ipynb",
]


def main(selection):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    todo = [nb for nb in NOTEBOOKS if not selection or nb[:2] in selection]
    for name in todo:
        print(f"Running {name} ...", flush=True)
        t0 = time.time()
        nb = nbformat.read(NB_DIR / name, as_version=4)
        client = NotebookClient(nb, timeout=None, kernel_name="python3",
                                resources={"metadata": {"path": str(NB_DIR)}})
        try:
            client.execute()
        finally:
            nbformat.write(nb, OUT_DIR / name)
        print(f"  done in {(time.time() - t0) / 60:.1f} min -> {OUT_DIR.relative_to(ROOT) / name}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
