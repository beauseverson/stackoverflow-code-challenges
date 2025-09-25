import unittest

from rng import LCG

class TestLCG(unittest.TestCase):
    def setUp(self):
        # Initialize LCG with a known seed for reproducibility
        self.lcg = LCG(seed=12345)

    def test_next_int(self):
        # Test the next_int method for expected output
        expected_values = [87628868, 71072467, 2332836374, 2726892157, 3908547000]
        for expected in expected_values:
            self.assertEqual(self.lcg.next_int(), expected)

    def test_next_int_range(self):
        # Test the next_int_range method for expected output within a range
        min_val = 10
        max_val = 50
        for _ in range(5):
            rand_val = self.lcg.next_int_range(min_val, max_val)
            self.assertTrue(min_val <= rand_val <= max_val)

    def test_compression_ratio(self):
        """Test that the compression ratio of generated integers is within expected bounds."""
        num_samples = 10000
        min_val = 1
        max_val = 1000
        
        samples = [self.lcg.next_int_range(min_val, max_val) for _ in range(num_samples)]
        
        unique_values = len(set(samples))
        compression_ratio = unique_values / num_samples
        
        # We expect a reasonable spread of values, so the ratio should be neither too low nor too high
        self.assertLess(compression_ratio, 0.3, "Compression ratio is too high, indicating poor uniqueness.")

    def test_uniform_distribution_within_range(self):
        """Test that generated floats are uniformly distributed (within tolerance)."""
        num_samples = 100000  # Large number of samples for statistical significance
        
        # We expect a mean of approximately 0.5 for numbers in [0.0, 1.0)
        expected_mean = 0.5 
        tolerance = 0.005  # A small error tolerance
        
        samples = [self.lcg.next_float() for _ in range(num_samples)]
        
        # Calculate the actual mean
        actual_mean = sum(samples) / num_samples
        
        # Test 1: Check if the mean is close to the expected value
        self.assertAlmostEqual(actual_mean, expected_mean, delta=tolerance,
            msg="Mean of samples is outside the expected uniform distribution range.")

        # Test 2: Check boundaries (ensure numbers stay within [0, 1))
        self.assertTrue(all(0.0 <= x < 1.0 for x in samples), 
            "Generated numbers are outside the [0.0, 1.0) range.")

if __name__ == "__main__":
    unittest.main()