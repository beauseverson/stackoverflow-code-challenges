import argparse
import time
from collections import Counter

# setup argparse to accept a (required) filenname argument
parser = argparse.ArgumentParser(description="A script that will find the most common occurance of an integer in a file.")
parser.add_argument("file", required=True, type=str, help="A required file argument")
args = parser.parse_args()

def find_most_frequent_counter(data_list):
    '''Find the most frequent element in a list using collections.Counter.'''
    if not data_list:
        return None

    counts = Counter(data_list)
    most_common_element, _ = counts.most_common(1)[0]

    return most_common_element

def main():
    '''Main function to execute the script logic.'''

    # load data from the specified file
    with open(args.file, "r") as file:
        data = [int(line) for line in file]

    result = find_most_frequent_counter(data)

    print(f"The most frequent element is: {result}")


if __name__ == "__main__":
    start_time = time.perf_counter()  # Start timing
    main()
    end_time = time.perf_counter()  # End timing
    execution_time = end_time - start_time
    print(f"Completed in: {execution_time:.4f} seconds")