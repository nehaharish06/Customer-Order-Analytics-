import unittest
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
loader = unittest.TestLoader()
suite = loader.discover("tests")

runner = unittest.TextTestRunner(verbosity=2)
result = runner.run(suite)

total = result.testsRun
failed = len(result.failures) + len(result.errors)
passed = total - failed

percentage = (passed / total) * 100 if total > 0 else 0

print("\n-----------------------------")
print("Test Case Report")
print("-----------------------------")
print(f"Total Test Cases : {total}")
print(f"Passed           : {passed}")
print(f"Failed           : {failed}")
print(f"Pass Percentage  : {percentage:.2f}%")
print("-----------------------------")