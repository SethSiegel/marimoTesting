# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "drawdata>=0.3.9",
#     "duckdb>=1.4.3",
#     "marimo>=0.19.0",
#     "polars>=1.37.1",
#     "pyarrow>=22.0.0",
#     "pyzmq>=27.1.0",
#     "sqlglot>=28.6.0",
# ]
# ///

import marimo

__generated_with = "0.19.4"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):

    slider = mo.ui.slider(0, 100, value=50)
    slider
    return (slider,)


@app.cell
def _(slider):
    slider.value
    return


@app.cell
def _():
    return


@app.cell
def _(widget):
    df = widget.data_as_polars
    return


@app.cell
def _(mo):
    _df = mo.sql(
        f"""
        SELECT * FROM df
        """
    )
    return


@app.cell
def _(mo):
    from drawdata import ScatterWidget

    widget = mo.ui.anywidget(ScatterWidget())
    widget
    return (widget,)


if __name__ == "__main__":
    app.run()
