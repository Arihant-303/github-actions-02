import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import calculator

def test_add():
    assert calculator.add(2, 3) == 5

def test_subtract():
    assert calculator.subtract(5, 2) == 3

def test_multiply():
    assert calculator.multiply(3, 4) == 12

def test_divide():
    assert calculator.divide(10, 2) == 5

def test_divide_zero():
    assert calculator.divide(5, 0) == "Cannot divide by zero"