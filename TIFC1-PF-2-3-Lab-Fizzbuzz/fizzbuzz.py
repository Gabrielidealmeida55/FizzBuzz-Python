def fizzbuzz(numero):

    if numero % 3 == 0 and numero % 5 == 0:
        return "FizzBuzz"

    elif numero % 3 == 0:
        return "Fizz"

    elif numero % 5 == 0:
        return "Buzz"

    else:
        return str(numero)
    
if __name__ == "__main__":
    for numero in range(1, 1001):
        print(fizzbuzz(numero))