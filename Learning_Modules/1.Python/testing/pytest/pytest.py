# pytest = A third-party testing framework that makes writing tests
# shorter and simpler than unittest.
# Install it once:   pip install pytest

# WHY USE IT?
#   1. Plain "assert" statements (no need to remember assertEqual, assertTrue, etc.)
#   2. Very clear failure messages (shows both values and where they differ)
#   3. Fixtures for reusable setup, parametrize for many inputs
#   4. Also runs old unittest tests, and has lots of plugins (pytest-cov, etc.)

# HOW TO RUN THIS FILE:
#   pytest pytest_notes.py -v
# NOTE: This file is not named test_*.py, so a plain "pytest" will not pick it
#       up automatically. Passing the file name explicitly makes pytest run it.
# NOTE: There is no "if __name__ == '__main__'" here. pytest is the runner.

import pytest


# CODE UNDER TEST
# In real projects this lives in its own file (e.g. main.py)
# and the test file imports it: from main import BankAccount

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient balance")
        self.balance -= amount


def is_even(n):
    return n % 2 == 0


def greet(name):
    print(f"Hello, {name}!")


class WeatherService:
    def get_temperature(self, city):
        raise RuntimeError("No real network calls in tests!")


# PART 1: DISCOVERY RULES AND YOUR FIRST TEST
# pytest finds tests automatically using NAMES:
#   - Files:     test_*.py  or  *_test.py
#   - Functions: names starting with  test_
#   - Classes:   names starting with  Test  (and NO __init__ method)
# No class needed. A plain function is enough.
#
# A test PASSES if nothing raises an error. It FAILS if an assert is False.

def test_is_even():
    assert is_even(4)                  # passes
    assert not is_even(5)              # passes

def test_deposit():
    acc = BankAccount("Sam", 1000)
    acc.deposit(500)
    assert acc.balance == 1500         # passes


# PART 2: PLAIN ASSERT (pytest's BIGGEST ADVANTAGE)
# Use the normal Python "assert" for everything:
#   assert a == b            assert a != b
#   assert x                 assert not x
#   assert item in items     assert isinstance(obj, Cls)
#   assert a > b
# When it fails, pytest shows the actual values, e.g.:
#   assert 1500 == 1400
# You can add your own message:  assert x == 5, "x should be 5"

def test_assert_variety():
    items = [1, 2, 3]
    assert 2 in items
    assert len(items) == 3
    assert isinstance(items, list)
    assert {"a": 1} == {"a": 1}


# PART 3: TESTING ERRORS WITH pytest.raises
# The test passes only if the given error is raised inside the with block.
#   match="text"  -> also checks the error message (uses regex search)
#   as exc_info   -> lets you inspect the error afterwards

def test_withdraw_too_much():
    acc = BankAccount("Sam", 100)
    with pytest.raises(ValueError):
        acc.withdraw(500)

def test_error_message():
    acc = BankAccount("Sam", 100)
    with pytest.raises(ValueError, match="Insufficient"):
        acc.withdraw(500)

def test_error_details():
    acc = BankAccount("Sam", 100)
    with pytest.raises(ValueError) as exc_info:
        acc.deposit(-5)
    assert str(exc_info.value) == "Deposit must be positive"


# PART 4: COMPARING FLOATS WITH pytest.approx
# Floats are not exact: 0.1 + 0.2 is 0.30000000000000004
# approx() allows a tiny tolerance.

def test_float():
    # assert 0.1 + 0.2 == 0.3               # FAILS
    assert 0.1 + 0.2 == pytest.approx(0.3)  # passes


# PART 5: FIXTURES (REUSABLE SETUP)
# A fixture is a function that prepares something a test needs.
#   @pytest.fixture   -> marks the function as a fixture
#   To use it, add the fixture NAME as a parameter of your test.
#   pytest sees the name, runs the fixture, and passes the result in.
# Compared to unittest's setUp: fixtures are picked per test,
# so each test asks only for what it needs.

@pytest.fixture
def account():
    return BankAccount("Sam", 1000)         # fresh object for every test


def test_withdraw(account):                 # "account" is injected automatically
    account.withdraw(300)
    assert account.balance == 700

def test_deposit_with_fixture(account):
    account.deposit(200)
    assert account.balance == 1200          # not affected by the test above


# FIXTURE WITH TEARDOWN (yield)
# Code BEFORE yield = setup.  Code AFTER yield = teardown (cleanup).
# The teardown runs even if the test fails.

@pytest.fixture
def log_list():
    print("\n[setup] create log")
    logs = []
    yield logs                              # the test receives this value
    print("[teardown] clear log")
    logs.clear()

def test_logging(log_list):
    log_list.append("started")
    assert log_list == ["started"]


# FIXTURE USING ANOTHER FIXTURE
# Fixtures can depend on other fixtures by listing them as parameters.

@pytest.fixture
def rich_account(account):
    account.deposit(9000)
    return account

def test_rich_account(rich_account):
    assert rich_account.balance == 10000


# FIXTURE SCOPE
# How often the fixture is re-created:
#   "function" (default) -> once per test
#   "class"              -> once per test class
#   "module"             -> once per file
#   "session"            -> once for the whole test run
# Use bigger scopes for expensive things (database connection, etc.)

@pytest.fixture(scope="module")
def shared_config():
    print("\n[setup] runs only once for this file")
    return {"env": "test"}

def test_config_a(shared_config):
    assert shared_config["env"] == "test"

def test_config_b(shared_config):
    assert "env" in shared_config           # same object, no second setup


# conftest.py
# If you put fixtures in a file named conftest.py, every test file in that
# folder (and subfolders) can use them with NO import. Good for shared fixtures.


# PART 6: PARAMETRIZE (MANY INPUTS, ONE TEST)
# Run the same test with different data instead of copy-pasting.
#   @pytest.mark.parametrize("arg_names", [list of values])
# Each row becomes its own test, and each is reported separately.

@pytest.mark.parametrize("number, expected", [
    (2, True),
    (3, False),
    (10, True),
    (7, False),
])
def test_is_even_many(number, expected):
    assert is_even(number) == expected      # runs 4 times

# ids= gives each case a readable name in the output
@pytest.mark.parametrize(
    "amount, final_balance",
    [(100, 1100), (500, 1500), (0.5, 1000.5)],
    ids=["small", "medium", "decimal"],
)
def test_deposit_param(account, amount, final_balance):
    account.deposit(amount)
    assert account.balance == final_balance

# Parametrize with errors
@pytest.mark.parametrize("bad_amount", [0, -1, -500])
def test_bad_deposits(account, bad_amount):
    with pytest.raises(ValueError):
        account.deposit(bad_amount)


# PART 7: MARKERS (LABEL TESTS)
#   @pytest.mark.skip(reason="..")         -> never run
#   @pytest.mark.skipif(condition, reason) -> skip if condition True
#   @pytest.mark.xfail(reason="..")        -> expected to fail (known bug)
#   @pytest.mark.slow  (custom)            -> your own label, run with: pytest -m slow
# NOTE: Custom markers should be registered in pytest.ini, otherwise pytest
#       shows a warning:
#           [pytest]
#           markers =
#               slow: tests that take a long time

import sys

@pytest.mark.skip(reason="Feature not built yet")
def test_future_feature():
    assert False

@pytest.mark.skipif(sys.platform == "win32", reason="Not for Windows")
def test_linux_only():
    assert True

@pytest.mark.xfail(reason="Known bug, fix pending")
def test_known_bug():
    assert 1 + 1 == 3                       # reported as "xfailed", not a failure


# PART 8: GROUPING TESTS IN A CLASS
# Optional. Use a class to group related tests.
# Class name must start with Test and have NO __init__.
# No need to inherit from anything. Use plain assert.

class TestBankAccount:

    def test_starts_with_balance(self, account):
        assert account.balance == 1000

    def test_owner(self, account):
        assert account.owner == "Sam"

    def test_withdraw_all(self, account):
        account.withdraw(1000)
        assert account.balance == 0


# PART 9: BUILT-IN FIXTURES (READY TO USE, NOTHING TO IMPORT)
#   tmp_path     -> a temporary folder, deleted automatically
#   capsys       -> captures what the code prints
#   monkeypatch  -> temporarily change attributes, dict items, env variables
# Just add the name as a test parameter.

def test_tmp_path(tmp_path):
    file = tmp_path / "note.txt"
    file.write_text("hello")
    assert file.read_text() == "hello"

def test_capsys(capsys):
    greet("Riya")
    out, err = capsys.readouterr()
    assert out == "Hello, Riya!\n"

def test_monkeypatch_env(monkeypatch):
    monkeypatch.setenv("APP_MODE", "test")
    import os
    assert os.getenv("APP_MODE") == "test"  # restored after the test


# PART 10: MOCKING WITH monkeypatch
# Replace a real (slow / risky) function with a fake one, only for this test.
# monkeypatch.setattr(Class, "method_name", fake_function)
# Everything is automatically undone after the test.

def describe_weather(service, city):
    return "Hot" if service.get_temperature(city) > 30 else "Cool"

def test_weather_with_monkeypatch(monkeypatch):
    monkeypatch.setattr(WeatherService, "get_temperature", lambda self, city: 40)
    assert describe_weather(WeatherService(), "Dubai") == "Hot"

# You can also use unittest.mock inside pytest tests:
#   from unittest.mock import Mock, patch
# For bigger projects, the plugin "pytest-mock" gives a "mocker" fixture.


# PART 11: USEFUL COMMAND LINE OPTIONS
#   pytest                         -> run all tests found from the current folder
#   pytest file.py                 -> one file
#   pytest file.py::test_name      -> one single test
#   pytest file.py::TestClass      -> one class
#   pytest -v                      -> verbose (shows every test name)
#   pytest -q                      -> quiet (short output)
#   pytest -s                      -> show print() output (no capturing)
#   pytest -x                      -> stop at the first failure
#   pytest --maxfail=2             -> stop after 2 failures
#   pytest -k "withdraw"           -> run tests whose name contains "withdraw"
#   pytest -m slow                 -> run only tests marked slow
#   pytest --lf                    -> re-run only the tests that failed last time
#   pytest --cov                   -> coverage report (needs: pip install pytest-cov)
#
# Reading the output:
#   .  = passed   F = failed   E = error   s = skipped   x = xfailed


# PART 12: unittest vs pytest (QUICK COMPARISON)
#   Feature        unittest                     pytest
#   Install        built in                     pip install pytest
#   Test style     class + TestCase required    plain functions are fine
#   Asserts        self.assertEqual(), etc.     plain assert
#   Setup          setUp / tearDown             fixtures (yield for teardown)
#   Many inputs    subTest                      @pytest.mark.parametrize
#   Output         basic                        detailed and colourful
#   Plugins        few                          many
# Both work. Use unittest when you can't install packages, pytest for everything else.