from medical_data_visualizer import draw_cat_plot, draw_heat_map


def main():
    # Generate the categorical plot and save
    cat_fig = draw_cat_plot()
    cat_fig.savefig('catplot.png')

    # Generate the heat map and save
    heat_fig = draw_heat_map()
    heat_fig.savefig('heatmap.png')


if __name__ == '__main__':
    main()
