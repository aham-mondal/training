# Unit Testing = Testing the smallest pieces of your code (functions / methods)
# on their own, to check each one gives the correct result.
# Python's built-in module for this is "unittest" (no install needed).

# WHY USE IT?
#   1. Catch bugs early, before the code reaches users
#   2. Change code later with confidence (re-run tests to see if anything broke)
#   3. Tests act as living documentation (they show how the code should behave)
# NOTE: A unit test checks ONE small thing. It should be fast and independent.

# HOW TO RUN THIS FILE:
#   python unit_testing_notes.py                  (uses unittest.main() at the bottom)
#   python -m unittest unit_testing_notes -v      (-v = verbose, shows each test name)

import sys
import unittest
from unittest.mock import Mock, patch


# CODE UNDER TEST
# These are the normal classes/functions we want to test.
# In real projects they live in their own file (e.g. calculator.py)
# and the test file imports them.

class Calculator:
    def add(self, a, b):
        return a + b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def is_even(self, n):
        return n % 2 == 0


class WeatherService:
    def get_temperature(self, city):
        # Imagine this calls a real website. We do NOT want that in a unit test
        # (slow, needs internet, result keeps changing).
        raise RuntimeError("No real network calls in tests!")


def describe_weather(service, city):
    temp = service.get_temperature(city)
    return "Hot" if temp > 30 else "Cool"


# PART 1: YOUR FIRST TEST
#   1. Import unittest
#   2. Create a class that inherits from unittest.TestCase
#   3. Every test method name MUST start with "test"
#      (otherwise unittest ignores it)
#   4. Use self.assertXxx() methods to check results
#
# A test PASSES if all asserts are true, FAILS if an assert is false,
# and shows an ERROR if the code crashes unexpectedly.

class TestBasics(unittest.TestCase):

    def test_add(self):
        calc = Calculator()
        self.assertEqual(calc.add(2, 3), 5)       # passes: 5 == 5

    def test_add_negative(self):
        calc = Calculator()
        self.assertEqual(calc.add(-1, -1), -2)    # passes

    def helper_method(self):
        # does NOT start with "test", so unittest will NOT run it
        pass


# PART 2: COMMON ASSERT METHODS
#   assertEqual(a, b)            -> a == b
#   assertNotEqual(a, b)         -> a != b
#   assertTrue(x)                -> bool(x) is True
#   assertFalse(x)               -> bool(x) is False
#   assertIs(a, b)               -> a is b
#   assertIsNone(x)              -> x is None
#   assertIsNotNone(x)           -> x is not None
#   assertIn(a, b)               -> a in b
#   assertNotIn(a, b)            -> a not in b
#   assertIsInstance(a, T)       -> isinstance(a, T)
#   assertGreater(a, b)          -> a > b
#   assertLess(a, b)             -> a < b
#   assertAlmostEqual(a, b)      -> a is almost equal to b (for floats)
#   assertListEqual / assertDictEqual / assertSetEqual -> compare collections
#   assertRaises(Error)          -> the code must raise that error
# TIP: Use the most specific assert. The failure message is clearer.

class TestAsserts(unittest.TestCase):

    def test_common_asserts(self):
        calc = Calculator()
        self.assertTrue(calc.is_even(4))
        self.assertFalse(calc.is_even(5))
        self.assertIn(3, [1, 2, 3])
        self.assertIsNone(None)
        self.assertIsInstance(calc, Calculator)
        self.assertGreater(10, 5)
        self.assertListEqual([1, 2], [1, 2])
        self.assertDictEqual({"a": 1}, {"a": 1})

    def test_float_comparison(self):
        # 0.1 + 0.2 is 0.30000000000000004 in Python, so assertEqual would FAIL
        # self.assertEqual(0.1 + 0.2, 0.3)       # AssertionError
        self.assertAlmostEqual(0.1 + 0.2, 0.3)   # passes (rounds to 7 places)


# PART 3: TESTING THAT AN ERROR IS RAISED
# Sometimes the CORRECT behaviour is to raise an error.
# Use assertRaises as a context manager (with block).
# The test passes only if the error happens inside the block.

class TestErrors(unittest.TestCase):

    def test_divide_by_zero(self):
        calc = Calculator()
        with self.assertRaises(ValueError):
            calc.divide(10, 0)                   # raises ValueError, so test passes

    def test_error_message(self):
        calc = Calculator()
        with self.assertRaises(ValueError) as ctx:
            calc.divide(10, 0)
        self.assertEqual(str(ctx.exception), "Cannot divide by zero")


# PART 4: setUp AND tearDown (PREPARE AND CLEAN UP)
# Without them, every test repeats the same setup code.
#   setUp()          -> runs BEFORE EACH test method
#   tearDown()       -> runs AFTER EACH test method (even if the test failed)
#   setUpClass()     -> runs ONCE before all tests in the class  (@classmethod)
#   tearDownClass()  -> runs ONCE after all tests in the class   (@classmethod)
# Each test gets a fresh setUp, so tests never affect each other.

class TestLifecycle(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        print("\n[setUpClass] once: e.g. connect to a database")

    @classmethod
    def tearDownClass(cls):
        print("[tearDownClass] once: e.g. close the database")

    def setUp(self):
        print("  [setUp] before each test")
        self.calc = Calculator()                 # fresh object for every test

    def tearDown(self):
        print("  [tearDown] after each test")

    def test_one(self):
        self.assertEqual(self.calc.add(1, 1), 2)

    def test_two(self):
        self.assertTrue(self.calc.is_even(10))


# PART 5: subTest (MANY INPUTS, ONE TEST)
# Loop over many inputs inside one test. If one input fails,
# subTest reports WHICH one failed and keeps going with the rest.

class TestSubTest(unittest.TestCase):

    def test_is_even_many_values(self):
        calc = Calculator()
        cases = [(2, True), (3, False), (10, True), (7, False)]
        for number, expected in cases:
            with self.subTest(number=number):
                self.assertEqual(calc.is_even(number), expected)


# PART 6: SKIPPING AND EXPECTED FAILURES
#   @unittest.skip("reason")           -> always skip
#   @unittest.skipIf(condition, "..")  -> skip if condition is True
#   @unittest.skipUnless(cond, "..")   -> skip unless condition is True
#   @unittest.expectedFailure          -> we KNOW it fails (a known bug)
# Skipped tests are reported, not hidden, so you won't forget them.

class TestSkipping(unittest.TestCase):

    @unittest.skip("Feature not built yet")
    def test_future_feature(self):
        self.fail("This never runs")

    @unittest.skipIf(sys.platform == "win32", "Not for Windows")
    def test_linux_only(self):
        self.assertTrue(True)

    @unittest.expectedFailure
    def test_known_bug(self):
        self.assertEqual(1 + 1, 3)               # fails, but counted as "expected"


# PART 7: MOCKING (FAKE THE OUTSIDE WORLD)
# A unit test should test YOUR code only, not the internet, database, or API.
# A MOCK is a fake object that pretends to be the real one.
# unittest.mock gives us:
#   Mock()                   -> a fake object; any attribute/method works on it
#   .return_value            -> what the fake method gives back
#   .side_effect             -> make the fake method raise an error (or return a sequence)
#   .assert_called_once_with -> check the fake was called the right way
#   patch / patch.object     -> temporarily REPLACE a real thing with a mock
#                               (restored automatically after the test)

class TestMocking(unittest.TestCase):

    def test_with_mock_object(self):
        fake_service = Mock()
        fake_service.get_temperature.return_value = 35      # fake answer

        result = describe_weather(fake_service, "Delhi")

        self.assertEqual(result, "Hot")
        fake_service.get_temperature.assert_called_once_with("Delhi")

    def test_mock_raising_error(self):
        fake_service = Mock()
        fake_service.get_temperature.side_effect = ConnectionError("Network down")

        with self.assertRaises(ConnectionError):
            describe_weather(fake_service, "Delhi")

    def test_with_patch_object(self):
        # Replace the REAL get_temperature with a fake, only inside this block
        with patch.object(WeatherService, "get_temperature", return_value=10) as fake:
            result = describe_weather(WeatherService(), "Oslo")

        self.assertEqual(result, "Cool")
        fake.assert_called_once_with("Oslo")
        # After the with block, WeatherService is back to normal

    # Same thing as a decorator: the mock is passed in as an extra argument
    @patch.object(WeatherService, "get_temperature", return_value=40)
    def test_patch_as_decorator(self, fake):
        self.assertEqual(describe_weather(WeatherService(), "Dubai"), "Hot")


# PART 8: NAMING AND ORGANISING TESTS (GOOD HABITS)
#   - File name:  test_<module>.py        (e.g. test_calculator.py)
#   - Class name: Test<Thing>             (e.g. TestCalculator)
#   - Method:     test_<what>_<condition> (e.g. test_divide_by_zero)
#   - One test = one behaviour. Keep tests independent of each other.
#   - Follow AAA: Arrange (set up) -> Act (call the code) -> Assert (check)


# PART 9: RUNNING TESTS FROM THE COMMAND LINE
#   python -m unittest                                -> auto-discover test_*.py in current folder
#   python -m unittest -v                             -> verbose output
#   python -m unittest test_file                      -> one file
#   python -m unittest test_file.TestClass            -> one class
#   python -m unittest test_file.TestClass.test_name  -> one single test
#   python -m unittest discover -s tests -p "test_*.py"  -> discover in a folder
#
# Reading the output:
#   .  = passed     F = failed     E = error     s = skipped     x = expected failure


if __name__ == "__main__":
    unittest.main(verbosity=2)