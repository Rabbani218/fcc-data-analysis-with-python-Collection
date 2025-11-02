from demographic_data_analyzer import calculate_demographic_data
import sys


if __name__ == '__main__':
    # Allow passing a custom data path as the first argument.
    if len(sys.argv) > 1:
        path = sys.argv[1]
        calculate_demographic_data(print_data=True, csv_path=path)
    else:
        calculate_demographic_data(print_data=True)
