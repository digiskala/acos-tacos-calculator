import unittest
from acos_tacos import calculate_acos_tacos


class TestAcosTacos(unittest.TestCase):
    def test_worked_example(self):
        r = calculate_acos_tacos(ad_spend=10000, ad_sales=50000,
                                 total_sales=125000)
        self.assertEqual(r["acos_pct"], 20)
        self.assertEqual(r["tacos_pct"], 8)
        self.assertEqual(r["roas"], 5)
        self.assertEqual(r["organic_sales"], 75000)
        self.assertEqual(r["organic_share_pct"], 60)

    def test_all_sales_from_ads(self):
        r = calculate_acos_tacos(5000, 25000, 25000)
        self.assertEqual(r["acos_pct"], r["tacos_pct"])
        self.assertEqual(r["organic_sales"], 0)

    def test_acos_above_100(self):
        r = calculate_acos_tacos(12000, 10000, 40000)
        self.assertEqual(r["acos_pct"], 120)
        self.assertTrue(any("above 100%" in n for n in r["interpretation"]))

    def test_roas_is_inverse_of_acos(self):
        r = calculate_acos_tacos(3000, 12000, 30000)
        self.assertAlmostEqual(r["roas"], 100 / r["acos_pct"])

    def test_invalid_inputs(self):
        for args in [(0, 100, 100), (100, 0, 100), (100, 100, 0),
                     (-1, 100, 100), (100, 200, 100)]:
            with self.assertRaises(ValueError):
                calculate_acos_tacos(*args)


if __name__ == "__main__":
    unittest.main()
