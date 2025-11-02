import unittest
import sea_level_predictor
import matplotlib as mpl
import numpy as np

class LinePlotTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = "Rise in Sea Level"
        self.assertEqual(actual, expected, "Expected line plot title to be 'Rise in Sea Level'")
    
    def test_plot_labels(self):
        actual = self.ax.get_xlabel()
        expected = "Year"
        self.assertEqual(actual, expected, "Expected line plot x-axis label to be 'Year'")
        actual = self.ax.get_ylabel()
        expected = "Sea Level (inches)"
        self.assertEqual(actual, expected, "Expected line plot y-axis label to be 'Sea Level (inches)'")

    def test_plot_data_points(self):
        actual = self.ax.get_children()[0]
        expected = 134
        self.assertEqual(len(actual.get_offsets()), expected, "Expected number of data points")
    
    def test_plot_lines(self):
        lines = self.ax.get_lines()
        expected = 2
        self.assertEqual(len(lines), expected, "Expected number of lines")
        
        expected = ((1880, 2050))
        actual = lines[0].get_xdata()
        self.assertEqual(actual[0], expected[0], "Expected different x-axis data for first line")
        self.assertEqual(actual[-1], expected[-1], "Expected different x-axis data for first line")

        expected = ((2000, 2050))
        actual = lines[1].get_xdata()
        self.assertEqual(actual[0], expected[0], "Expected different x-axis data for second line")
        self.assertEqual(actual[-1], expected[-1], "Expected different x-axis data for second line")

if __name__ == "__main__":
    unittest.main()