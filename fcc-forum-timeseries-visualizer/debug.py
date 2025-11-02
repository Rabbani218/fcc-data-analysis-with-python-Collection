import pandas as pd

def test_load():
    url = "https://raw.githubusercontent.com/freeCodeCamp/boilerplate-page-view-time-series-visualizer/main/fcc-forum-pageviews.csv"
    df = pd.read_csv(url)
    print("Original data mean:", df['value'].mean())
    
    # Clean data
    df = df[(df['value'] >= df['value'].quantile(0.025)) & 
            (df['value'] <= df['value'].quantile(0.975))]
    print("Cleaned data mean:", df['value'].mean())

if __name__ == "__main__":
    test_load()