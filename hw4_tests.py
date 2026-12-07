import unittest
import hw4
from hw3_tests import reduced_data

class TestHW4(unittest.TestCase):

    # Test parse_operation
    def test_parse_filter_gt(self):
        result = hw4.parse_operation("filter-gt:Education.High School or Higher:80")
        self.assertEqual(["filter-gt", "Education.High School or Higher", 80.0], result)

    def test_parse_whitespace(self):
        result = hw4.parse_operation(" filter-state : CA ")
        self.assertEqual(["filter-state", "CA"], result)

    def test_parse_invalid_number(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("filter-gt:Education.High School or Higher:abc")

    def test_parse_wrong_argument_count(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("filter-state")

    def test_parse_invalid_field(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("percent:Education.Invalid Field")

    def test_parse_unknown_operation(self):
        with self.assertRaises(ValueError):
            hw4.parse_operation("invalid-operation")

    # Test filter_counties
    def test_filter_counties_greater_than(self):
        result = hw4.filter_counties(reduced_data, "filter-gt", "Education.Bachelor's Degree or Higher", 30.0)
        self.assertEqual(["San Luis Obispo County", "Yolo County"], [i.county for i in result])

    def test_filter_counties_less_than(self):
        result = hw4.filter_counties(reduced_data, "filter-lt", "Education.High School or Higher", 80.0)
        self.assertEqual([], result)

    def test_filter_strict_threshold(self):
        result = hw4.filter_counties(reduced_data, "filter-gt", "Education.Bachelor's Degree or Higher", 31.5)
        self.assertEqual(["Yolo County"], [i.county for i in result])

    # Test population_for_field
    def test_population_for_education(self):
        result = hw4.population_for_field(reduced_data, "Education.Bachelor's Degree or Higher")
        self.assertAlmostEqual(195114.091, result)

    def test_population_for_ethnicity(self):
        result = hw4.population_for_field(reduced_data, "Ethnicities.Two or More Races")
        self.assertAlmostEqual(23613.951, result)

    def test_population_for_poverty(self):
        result = hw4.population_for_field(reduced_data, "Income.Persons Below Poverty Level")
        self.assertAlmostEqual(107711.714, result)

    # Test percentage_for_field
    def test_percentage_for_education(self):
        result = hw4.percentage_for_field(reduced_data, "Education.Bachelor's Degree or Higher")
        self.assertAlmostEqual(29.7514826635, result)

    def test_percentage_for_poverty(self):
        result = hw4.percentage_for_field(reduced_data, "Income.Persons Below Poverty Level")
        self.assertAlmostEqual(16.4241504819, result)

    def test_percentage_zero_population(self):
        with self.assertRaises(ValueError):
            hw4.percentage_for_field([], "Income.Persons Below Poverty Level")

    # Test execute_operation
    def test_execute_filter_state(self):
        result = hw4.execute_operation(reduced_data, ["filter-state", "CA"])
        self.assertEqual(["San Luis Obispo County", "Yolo County"], [i.county for i in result])

    def test_execute_chained_filters(self):
        result = hw4.execute_operation(reduced_data, ["filter-state", "CA"])
        result = hw4.execute_operation(result, ["filter-gt", "Education.Bachelor's Degree or Higher", 35.0])
        self.assertEqual(["Yolo County"], [i.county for i in result])

    def test_execute_empty_result(self):
        result = hw4.execute_operation(reduced_data, ["filter-state", "ZZ"])
        self.assertEqual([], result)

    def test_execute_population_total(self):
        result = hw4.execute_operation(reduced_data, ["population-total"])
        self.assertEqual(reduced_data, result)


if __name__ == "__main__":
    unittest.main()