"""Exécution locale du notebook dans un processus Python neuf, sans serveur Jupyter."""
import os
from pathlib import Path

import nbformat
from IPython.core.interactiveshell import InteractiveShell
from IPython.utils.capture import capture_output


def main():
    base = Path(__file__).resolve().parent
    if not (base / "dataset/hotel_bookings.csv").is_file():
        raise SystemExit("Placer le fichier source dans 06_Notebooks/dataset/")
    os.chdir(base)
    nb = nbformat.read("main.ipynb", as_version=4)
    shell = InteractiveShell.instance()
    import matplotlib
    matplotlib.use("module://matplotlib_inline.backend_inline")
    from matplotlib_inline.backend_inline import configure_inline_support
    configure_inline_support(shell, "inline")
    count = 0
    for i, cell in enumerate(nb.cells, 1):
        if cell.cell_type != "code":
            continue
        count += 1
        with capture_output() as captured:
            result = shell.run_cell(cell.source, store_history=False)
        if not result.success:
            print(f"Erreur dans la cellule {i}")
            result.raise_error()
        cell.execution_count = count
        cell.outputs = [nbformat.v4.new_output("stream", name=name, text=value)
                        for name, value in (("stdout", captured.stdout), ("stderr", captured.stderr))
                        if value]
        for obj in captured.outputs:
            cell.outputs.append(nbformat.v4.new_output("display_data", data=obj.data,
                                                       metadata=obj.metadata))
    nbformat.validate(nb)
    nbformat.write(nb, "powerbi/main_execute.ipynb")
    print(f"{count} cellules exécutées. Voir 06_Notebooks/powerbi/main_execute.ipynb")


if __name__ == "__main__":
    main()
