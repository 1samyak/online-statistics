import statistics
import unittest
from online_stats import OnlineStats


class TestOnlineStats(unittest.TestCase):
    def test_population_and_sample(self):
        data = [1, 4, 2, 7, 9]
        stats = OnlineStats().extend(data)
        self.assertAlmostEqual(stats.mean, statistics.mean(data))
        self.assertAlmostEqual(stats.variance(), statistics.pvariance(data))
        self.assertAlmostEqual(stats.variance(sample=True), statistics.variance(data))

    def test_empty_and_singleton(self):
        stats = OnlineStats()
        self.assertIsNone(stats.mean)
        self.assertIsNone(stats.stddev())
        stats.add(4)
        self.assertEqual(stats.stddev(), 0)
        self.assertIsNone(stats.variance(sample=True))

    def test_merge_matches_one_pass(self):
        a = OnlineStats().extend([1, 2, 3])
        b = OnlineStats().extend([7, 9])
        a.merge(b)
        all_values = [1, 2, 3, 7, 9]
        self.assertEqual(a.count, 5)
        self.assertAlmostEqual(a.mean, statistics.mean(all_values))
        self.assertAlmostEqual(a.variance(), statistics.pvariance(all_values))
        self.assertEqual(b.count, 2)

    def test_large_offset(self):
        stats = OnlineStats().extend([1e12 + i for i in range(5)])
        self.assertAlmostEqual(stats.variance(), 2.0)

    def test_reject_nonfinite(self):
        with self.assertRaises(ValueError):
            OnlineStats().add(float("nan"))

    def test_merge_empty(self):
        a = OnlineStats().merge(OnlineStats().extend([3, 5]))
        a.merge(OnlineStats())
        self.assertEqual(a.mean, 4)
        self.assertEqual(a.count, 2)


if __name__ == "__main__":
    unittest.main()
