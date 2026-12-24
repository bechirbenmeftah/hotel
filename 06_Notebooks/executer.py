"""Exécute toutes les cellules depuis un noyau neuf, sans modifier le notebook source."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient

if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    if not (base / "dataset/hotel_bookings.csv").is_file():
        raise SystemExit("Placer le fichier source dans 06_Notebooks/dataset/")
    nb = nbformat.read(base / "main.ipynb", as_version=4)
    client = NotebookClient(nb, timeout=600, kernel_name="python3",
                            resources={"metadata": {"path": str(base)}})
    client.execute()
    target = base / "powerbi/main_execute.ipynb"
    nbformat.write(nb, target)
    print(f"Exécution terminée. Résultats dans {target}")
