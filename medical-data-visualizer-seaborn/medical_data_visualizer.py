import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import the data from medical_examination.csv and assign it to the df variable.
df = pd.read_csv('medical_examination.csv')

# Add an overweight column to the data.
# BMI = weight(kg) / (height(m))^2 -> height provided in cm
height_m = df['height'] / 100
bmi = df['weight'] / (height_m ** 2)
df['overweight'] = (bmi > 25).astype(int)

# Normalize data by making 0 always good and 1 always bad for cholesterol and gluc
df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
df['gluc'] = (df['gluc'] > 1).astype(int)


def draw_cat_plot():
    """Draw the categorical plot as specified in the project.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated categorical plot figure.
    """
    # Create DataFrame for cat plot using pd.melt
    df_cat = pd.melt(df,
                     id_vars=['cardio'],
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    # Group and reformat the data to split it by cardio and show counts
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')

    # Draw the catplot using seaborn
    fig = sns.catplot(
        data=df_cat,
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        kind='bar'
    ).fig

    # Do not modify the next two lines (per project instruction)
    return fig


def draw_heat_map():
    """Draw the heat map as specified in the project.

    Returns
    -------
    fig : matplotlib.figure.Figure
        The generated heat map figure.
    """
    # Clean the data
    df_heat = df.copy()

    # Keep rows where ap_lo <= ap_hi
    df_heat = df_heat[df_heat['ap_lo'] <= df_heat['ap_hi']]

    # Keep height between 2.5th and 97.5th percentiles
    h_low = df_heat['height'].quantile(0.025)
    h_high = df_heat['height'].quantile(0.975)
    df_heat = df_heat[(df_heat['height'] >= h_low) & (df_heat['height'] <= h_high)]

    # Keep weight between 2.5th and 97.5th percentiles
    w_low = df_heat['weight'].quantile(0.025)
    w_high = df_heat['weight'].quantile(0.975)
    df_heat = df_heat[(df_heat['weight'] >= w_low) & (df_heat['weight'] <= w_high)]

    # Calculate the correlation matrix
    corr = df_heat.corr()

    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw the heatmap with seaborn
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        cmap='coolwarm',
        vmax=0.3,
        center=0,
        square=True,
        linewidths=.5,
        cbar_kws={"shrink": .5}
    )

    # Do not modify the next two lines (per project instruction)
    return fig


if __name__ == '__main__':
    # When run directly, generate and save the figures for manual inspection
    cat_fig = draw_cat_plot()
    cat_fig.savefig('catplot.png')

    heat_fig = draw_heat_map()
    heat_fig.savefig('heatmap.png')
