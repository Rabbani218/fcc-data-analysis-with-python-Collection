import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')

import medical_data_visualizer as mdv


def test_dataframe_loaded():
    assert isinstance(mdv.df, pd.DataFrame)
    # Expect some rows and columns
    assert mdv.df.shape[0] > 0
    assert 'overweight' in mdv.df.columns


def test_overweight_values():
    # Overweight column should contain only 0 and 1
    vals = set(mdv.df['overweight'].unique().tolist())
    assert vals.issubset({0, 1})


def test_draw_cat_plot_returns_figure():
    fig = mdv.draw_cat_plot()
    # matplotlib Figure check
    import matplotlib.figure
    assert isinstance(fig, matplotlib.figure.Figure)


def test_draw_heat_map_returns_figure():
    fig = mdv.draw_heat_map()
    import matplotlib.figure
    assert isinstance(fig, matplotlib.figure.Figure)
