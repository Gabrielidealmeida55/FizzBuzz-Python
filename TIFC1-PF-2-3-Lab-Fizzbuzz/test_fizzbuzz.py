from fizzbuzz import fizzbuzz

def test_fizzbuzz_10():

    input_array = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    expected_array = [
        "1", "2", "Fizz", "4", "Buzz",
        "Fizz", "7", "8", "Fizz", "Buzz"
    ]

    output_array = [fizzbuzz(numero) for numero in input_array]

    assert output_array == expected_array