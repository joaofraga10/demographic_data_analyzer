from demographic_data_analyzer import calculate_demographic_data

if __name__ == "__main__":
    calculate_demographic_data(print_data=True)

    # Run tests if available
    try:
        import unittest
        import test_module
        unittest.main(module=test_module, exit=False)
    except Exception as e:
        print("Unit tests not executed:", e)
