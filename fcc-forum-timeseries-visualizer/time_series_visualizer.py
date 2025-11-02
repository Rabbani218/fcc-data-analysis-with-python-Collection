import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
def load_data():
    try:
        # Try to read from local file first
        df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    except FileNotFoundError:
        # If local file not found, download from URL
        url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/main/fcc-forum-pageviews.csv"
        df = pd.read_csv(url)
        df.to_csv('fcc-forum-pageviews.csv')  # Save locally for future use
        df = pd.read_csv('fcc-forum-pageviews.csv', index_col='date', parse_dates=True)
    
    # Clean data by filtering out days when page views were in top 2.5% or bottom 2.5%
    # First get the quantile values
    lower_bound = df['value'].quantile(0.025)
    upper_bound = df['value'].quantile(0.975)
    
    # Then filter the dataframe
    df = df[(df['value'] >= lower_bound) & (df['value'] <= upper_bound)]
    
    return df

# Create line plot
def draw_line_plot():
    # Create a copy of the data
    df = load_data()
    
    # Create figure and plot
    fig, ax = plt.subplots(figsize=(15, 5))
    ax.plot(df.index, df['value'], 'r', linewidth=1)
    
    # Set title and labels
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    
    # Save image and return fig
    plt.tight_layout()
    fig.savefig('line_plot.png')
    return fig

# Create bar plot
def draw_bar_plot():
    # Create a copy of the data
    df = load_data()
    
    # Prepare data for plotting
    df['year'] = df.index.year
    df['month'] = df.index.month
    df_bar = df.groupby(['year', 'month'])['value'].mean().unstack()
    
    # Create figure and plot
    fig = df_bar.plot(kind='bar', figsize=(15, 10)).figure
    plt.legend(labels=['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December'],
              title='Months')
    
    # Set labels
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    
    # Save image and return fig
    plt.tight_layout()
    fig.savefig('bar_plot.png')
    return fig

# Create box plots
def draw_box_plot():
    # Create a copy of the data
    df = load_data()
    df.reset_index(inplace=True)
    
    # Prepare data for plotting
    df['year'] = [d.year for d in df.date]
    df['month'] = [d.strftime('%b') for d in df.date]
    
    # Create figure for subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 10))
    
    # Year-wise Box Plot
    sns.boxplot(x='year', y='value', data=df, ax=ax1)
    ax1.set_title('Year-wise Box Plot (Trend)')
    ax1.set_xlabel('Year')
    ax1.set_ylabel('Page Views')
    
    # Month-wise Box Plot
    month_order = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                   'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    sns.boxplot(x='month', y='value', data=df, order=month_order, ax=ax2)
    ax2.set_title('Month-wise Box Plot (Seasonality)')
    ax2.set_xlabel('Month')
    ax2.set_ylabel('Page Views')
    
    # Save image and return fig
    plt.tight_layout()
    fig.savefig('box_plot.png')
    return fig
