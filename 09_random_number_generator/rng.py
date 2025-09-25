import time
import argparse

class LCG:
    """
    A simple Linear Congruential Generator (LCG) implementation.
    """
    def __init__(self, seed=None, multiplier=1664525, increment=1013904223, modulus=2**32):
        """
        Initializes the LCG with a seed and standard parameters.
        Default parameters are common choices for 32-bit LCGs.

        :param seed: The initial value for the generator.
        :param multiplier: The multiplier.
        :param increment: The increment.
        :param modulus: The modulus.
        """
        self.state = seed if seed is not None else int(time.time()) % 1000000
        self.multiplier = multiplier
        self.increment = increment
        self.modulus = modulus

    def next_int(self):
        """
        Calculates and returns the next pseudo-random integer in the sequence.
        """
        # Apply the LCG formula: X_n+1 = (a * X_n + c) mod m
        self.state = (self.multiplier * self.state + self.increment) % self.modulus
        return self.state

    def next_float(self):
        """
        Calculates and returns the next pseudo-random float in the range [0.0, 1.0).
        """
        return self.next_int() / self.modulus

    def next_int_range(self, min_val, max_val):
        """
        Calculates the next pseudo-random integer within a specified range.
        This will scale the output of next_int() to the desired range,
        with min_val and max_val inclusive.
        """
        # Get the next integer
        next_val = self.next_int()

        # Scale the integer result to the specified range
        return min_val + (next_val % (max_val - min_val + 1))
    
    def next_float_range(self, min_val, max_val):
        """
        Calculates the next pseudo-random float within a specified range.
        This will scale the output of next_float() to the desired range,
        with min_val and max_val exclusive (to avoid numbers slightly over 100).
        """
        # Get the next float
        next_val = self.next_float()

        # Scale the float result to the specified range
        return min_val + (next_val * (max_val - min_val + 1))


if __name__ == "__main__":
    # get a timesensitive seed for default value if no seed is specified
    timesensitive_seed = int(time.time()) % 1000000

    argparser = argparse.ArgumentParser(description="A simple Linear Congruential Generator (LCG) implementation.")
    argparser.add_argument("--seed", type=int, default=timesensitive_seed, help="Seed value for the generator (default: current time mod 1,000,000)")
    argparser.add_argument("--count", type=int, default=10, help="Number of random numbers to generate (default: 10)")
    argparser.add_argument("--use_range", type=bool, default=False, help="Whether to generate numbers within a specific range (default: True)")
    argparser.add_argument("--min", type=int, default=0, help="Minimum value for the random number range (default: 0). Ignored if --use_range is False")
    argparser.add_argument("--max", type=int, default=100, help="Maximum value for the random number range (default: 100). Ignored if --use_range is False")
    args = argparser.parse_args()

    # run the generator and print results
    lcg = LCG(seed=args.seed)
    for _ in range(args.count):
        if not args.use_range:
            print(lcg.next_float())
        else:
            print(lcg.next_float_range(args.min, args.max))
