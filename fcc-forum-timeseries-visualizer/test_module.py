import unittest
import time_series_visualizer
import matplotlib as mpl

class DataCleaningTestCase(unittest.TestCase):
    def test_data_cleaning(self):
        # Test that the data is cleaned properly
        df = time_series_visualizer.load_data()
        actual = df['value'].mean()
        expected = 138000
        self.assertAlmostEqual(actual, expected, delta=1000, 
                             msg="Expected cleaning to result in value average of roughly 138000")
        
class LinePlotTestCase(unittest.TestCase):
    def test_line_plot(self):
        # Test that the line plot is created with correct labels
        fig = time_series_visualizer.draw_line_plot()
        ax = fig.axes[0]
        
        self.assertEqual(ax.get_xlabel(), 'Date', "Expected line plot xlabel to be 'Date'")
        self.assertEqual(ax.get_ylabel(), 'Page Views', "Expected line plot ylabel to be 'Page Views'")
        self.assertEqual(ax.get_title(), 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019', 
                        "Expected line plot title to be 'Daily freeCodeCamp Forum Page Views 5/2016-12/2019'")

class BarPlotTestCase(unittest.TestCase):
    def test_bar_plot(self):
        # Test that the bar plot is created with correct labels
        fig = time_series_visualizer.draw_bar_plot()
        ax = fig.axes[0]
        
        self.assertEqual(ax.get_xlabel(), 'Years', "Expected bar plot xlabel to be 'Years'")
        self.assertEqual(ax.get_ylabel(), 'Average Page Views', "Expected bar plot ylabel to be 'Average Page Views'")
        self.assertEqual(ax.get_legend().get_title().get_text(), 'Months', 
                        "Expected bar plot legend title to be 'Months'")

class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot(self):
        # Test that the box plots are created with correct labels
        fig = time_series_visualizer.draw_box_plot()
        ax1, ax2 = fig.axes

        self.assertEqual(ax1.get_xlabel(), 'Year', "Expected box plot 1 xlabel to be 'Year'")
        self.assertEqual(ax1.get_ylabel(), 'Page Views', "Expected box plot 1 ylabel to be 'Page Views'")
        self.assertEqual(ax1.get_title(), 'Year-wise Box Plot (Trend)', 
                        "Expected box plot 1 title to be 'Year-wise Box Plot (Trend)'")
        
        self.assertEqual(ax2.get_xlabel(), 'Month', "Expected box plot 2 xlabel to be 'Month'")
        self.assertEqual(ax2.get_ylabel(), 'Page Views', "Expected box plot 2 ylabel to be 'Page Views'")
        self.assertEqual(ax2.get_title(), 'Month-wise Box Plot (Seasonality)', 
                        "Expected box plot 2 title to be 'Month-wise Box Plot (Seasonality)'")

def run_tests():
    test_suite = unittest.TestLoader().loadTestsFromTestCase(DataCleaningTestCase)
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(LinePlotTestCase))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(BarPlotTestCase))
    test_suite.addTests(unittest.TestLoader().loadTestsFromTestCase(BoxPlotTestCase))
    
    unittest.TextTestRunner(verbosity=2).run(test_suite)
