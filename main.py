import mean_var_std
from test_module import run_tests

# Test the calculate function
print("Testing calculate([0,1,2,3,4,5,6,7,8]):")
print(mean_var_std.calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))

print("\n" + "=" * 50 + "\n")

# Run unit tests
print("Running unit tests...")
run_tests()
