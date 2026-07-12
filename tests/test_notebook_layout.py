from pathlib import Path

import nbformat


NOTEBOOK = Path(__file__).resolve().parents[1] / "01_cifar10_eda.ipynb"


def test_narrative_is_kept_out_of_python_cells():
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    code = "\n".join(
        cell.source for cell in notebook.cells if cell.cell_type == "code"
    )
    markdown = "\n".join(
        cell.source for cell in notebook.cells if cell.cell_type == "markdown"
    )

    forbidden_code = (
        "display(Markdown",
        "from IPython.display import Markdown",
        "**Finding",
        "**Why it matters",
        "**Decision",
        "print(",
    )
    for token in forbidden_code:
        assert token not in code, f"Narrative token remains in Python: {token}"

    assert markdown.count("**Finding") >= 8
    assert markdown.count("**Why it matters") >= 8
    assert markdown.count("**Decision") >= 8


def test_notebook_remains_clean_and_valid():
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    nbformat.validate(notebook)

    for cell in notebook.cells:
        if cell.cell_type == "code":
            compile(cell.source, "<notebook-cell>", "exec")
            assert cell.execution_count is None
            assert cell.outputs == []
