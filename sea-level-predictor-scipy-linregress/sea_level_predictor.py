import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')
    
    # Check which dataset format we have
    if 'Year' in df.columns:
        # EPA dataset format
        year_col = 'Year'
        level_col = 'CSIRO Adjusted Sea Level'
        yearly_data = df
    else:
        # GMSL dataset format
        df['Year'] = pd.to_datetime(df['Time']).dt.year
        df['Sea Level'] = df['GMSL (smoothed)'].fillna(df['GMSL (monthly)'])
        # Convert mm to inches (1 inch = 25.4 mm)
        df['Sea Level'] = df['Sea Level'] / 25.4
        yearly_data = df.groupby('Year')['Sea Level'].mean().reset_index()
        year_col = 'Year'
        level_col = 'Sea Level'

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(yearly_data[year_col], yearly_data[level_col], c='b', alpha=0.5)

    # First line of best fit (1880-2050)
    slope, intercept, r_value, p_value, std_err = linregress(yearly_data[year_col], yearly_data[level_col])
    
    # Create array of years from 1880 to 2050
    future_years = range(1880, 2051)
    line_of_best_fit = [slope * year + intercept for year in future_years]
    
    plt.plot(future_years, line_of_best_fit, 'r', label='Best Fit Line (1880-2050)')

    # Second line of best fit (2000-2050)
    recent_data = yearly_data[yearly_data[year_col] >= 2000]
    slope_recent, intercept_recent, r_value, p_value, std_err = linregress(
        recent_data[year_col], recent_data[level_col]
    )
    
    # Create array of years from 2000 to 2050
    future_years_recent = range(2000, 2051)
    line_of_best_fit_recent = [slope_recent * year + intercept_recent for year in future_years_recent]
    
    plt.plot(future_years_recent, line_of_best_fit_recent, 'g', label='Best Fit Line (2000-2050)')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()

    # Save plot and return it
    plt.savefig('sea_level_plot.png')
    return plt.gca()