import json
import os

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


REQUIRED_VARIABLES = {
    "inventory",
    "sales",
    "inventory_raw",
    "sales_raw",
    "snapshot",
    "clearance_candidates",
    "eligible_candidates",
    "base_demand_matrix",
    "elasticity_results",
    "evaluation_results",
    "weekly_test",
    "price_mismatch_rate",
    "observation_start",
    "observation_end",
    "train_end",
    "validation_end",
    "train",
    "validation",
    "test"
}


def execute_notebook(notebook_path, logger=print):
    path = Path(notebook_path).resolve()

    if not path.is_file():
        raise FileNotFoundError(
            f"Notebook tidak ditemukan: {path}"
        )

    for filename in [
        "retail_inventory_ml_apl.csv",
        "retail_sales_ml_apl.csv"
    ]:
        if not (path.parent / filename).is_file():
            raise FileNotFoundError(filename)

    notebook = json.loads(
        path.read_text(encoding="utf-8")
    )

    namespace = {
        "__name__": "__main__"
    }

    original_directory = Path.cwd()
    original_show = plt.show

    plt.show = lambda *args, **kwargs: None

    try:
        os.chdir(path.parent)

        for index, cell in enumerate(
            notebook["cells"],
            start=1
        ):
            if cell["cell_type"] != "code":
                continue

            source = "".join(cell["source"])

            logger(f"Menjalankan cell {index}")

            exec(
                compile(
                    source,
                    f"{path.name}:cell-{index}",
                    "exec"
                ),
                namespace
            )

            plt.close("all")

            if REQUIRED_VARIABLES.issubset(namespace):
                break

        missing = REQUIRED_VARIABLES.difference(
            namespace
        )

        if missing:
            raise ValueError(
                f"Variabel notebook tidak ditemukan: {sorted(missing)}"
            )

        return namespace

    finally:
        plt.show = original_show
        plt.close("all")
        os.chdir(original_directory)