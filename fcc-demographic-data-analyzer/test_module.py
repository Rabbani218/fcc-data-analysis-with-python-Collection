import unittest
from demographic_data_analyzer import calculate_demographic_data


class TestDemographicDataAnalyzer(unittest.TestCase):
    def setUp(self):
        # Use the dataset in the repo
        self.results = calculate_demographic_data(print_data=False, csv_path='adult-Dataset/adult.data')

    def test_race_count(self):
        race_count = self.results['race_count'].to_dict()
        self.assertEqual(race_count.get('White'), 27816)
        self.assertEqual(race_count.get('Black'), 3124)
        self.assertEqual(race_count.get('Asian-Pac-Islander'), 1039)

    def test_average_age_men(self):
        self.assertAlmostEqual(self.results['average_age_men'], 39.4, places=1)

    def test_percentage_bachelors(self):
        self.assertAlmostEqual(self.results['percentage_bachelors'], 16.4, places=1)

    def test_higher_lower_education_rich(self):
        self.assertAlmostEqual(self.results['higher_education_rich'], 46.5, places=1)
        self.assertAlmostEqual(self.results['lower_education_rich'], 17.4, places=1)

    def test_min_work_hours_and_rich_percentage(self):
        self.assertEqual(self.results['min_work_hours'], 1)
        self.assertAlmostEqual(self.results['rich_percentage_min_workers'], 10.0, places=1)

    def test_highest_earning_country(self):
        self.assertEqual(self.results['highest_earning_country'], 'Iran')
        self.assertAlmostEqual(self.results['highest_earning_country_percentage'], 41.9, places=1)

    def test_top_IN_occupation(self):
        self.assertEqual(self.results['top_IN_occupation'], 'Prof-specialty')


if __name__ == '__main__':
    unittest.main()
