import pytest
from BMI_calculator import Bmi_calculator

@pytest.fixture
def bmi_calculator():
    calculator = Bmi_calculator()
    return calculator

# Test for valid_Number function
def test_valid_number_valid_input(bmi_calculator):
    #Test for valid numeric values
    assert bmi_calculator.valid_Number("123") is True
    assert bmi_calculator.valid_Number("45.67") is True

def test_valid_number_invalid_input(bmi_calculator):
    #Test for invalid numeric values
    assert bmi_calculator.valid_Number("abc") is False
    assert bmi_calculator.valid_Number("12.34.56") is False
    assert bmi_calculator.valid_Number("") is False
    assert bmi_calculator.valid_Number(" ") is False

# Test for calculate function
def test_calculate_empty_fields(bmi_calculator):
    #Test when text fields are empty
    bmi_calculator.weight_given.set("")  # Set empty input data
    bmi_calculator.height_given.set("")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "pola wysokości oraz wagi nie mogą być puste"

def test_calculate_invalid_inputs(bmi_calculator):
    #Test when user provides non-numeric data
    bmi_calculator.weight_given.set("abc")
    bmi_calculator.height_given.set("xyz")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "można wpisać tylko liczby"

def test_calculate_zero_values(bmi_calculator):
    #Test when user provides 0 as input data.
    bmi_calculator.weight_given.set("0")
    bmi_calculator.height_given.set("0")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "waga oraz wysokość nie mogą być równe 0"

#Tests for conditions
def test_calculate_bmi_starvation(bmi_calculator):
    #Test for BMI values in the starvation range
    bmi_calculator.weight_given.set("23")
    bmi_calculator.height_given.set("123")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") =="wygłodzenie"

def test_calculate_bmi_emaciation(bmi_calculator):
    #Test for BMI values in the emaciation range
    bmi_calculator.weight_given.set("25")
    bmi_calculator.height_given.set("123")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") =="wychudzenie"

def test_calculate_bmi_underweight(bmi_calculator):
    #Test for BMI values in the underweight range
    bmi_calculator.weight_given.set("27")  
    bmi_calculator.height_given.set("123")  
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "niedowaga"

def test_calculate_bmi_healthy(bmi_calculator):
    #Test for BMI values in the normal weight range
    bmi_calculator.weight_given.set("34")  
    bmi_calculator.height_given.set("123")  
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "waga prawidłowa"

def test_calculate_bmi_overweight(bmi_calculator):
    #Test for BMI values in the overweight range
    bmi_calculator.weight_given.set("40")  
    bmi_calculator.height_given.set("123")  
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "nadwaga"

def test_calculate_bmi_obesity_I(bmi_calculator):
    #Test for BMI values in the first-degree obesity range
    bmi_calculator.weight_given.set("46")  
    bmi_calculator.height_given.set("123")  
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "otyłosc stopnia I"


def test_calculate_bmi_obesity_II(bmi_calculator):
    #Test for BMI values in the second-degree obesity range
    bmi_calculator.weight_given.set("55")  
    bmi_calculator.height_given.set("123")
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "otyłosc stopnia II"

def test_calculate_bmi_obesity_III(bmi_calculator):
    #Test for BMI values in the third-degree obesity range
    bmi_calculator.weight_given.set("123")  
    bmi_calculator.height_given.set("123")  
    bmi_calculator.calculate()
    assert bmi_calculator.outcome.cget("text") == "otyłosc stopnia III"




