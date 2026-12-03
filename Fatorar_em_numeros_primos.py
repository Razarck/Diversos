def get_next_prime (dividend,divisor):
    next_prime = divisor + 1
    while dividend % next_prime != 0:
        cont = 0    
        for i in range(1, next_prime + 1):
            if next_prime % i == 0:
                cont += 1
        if cont < 3:
            return next_prime
        next_prime += 1
    return next_prime    

def division (number):
    factors = []
    dividend = number
    divisor = 2
    while dividend > 1: #1
        while dividend % divisor != 0:
            divisor =  get_next_prime(dividend, divisor)
        dividend /= divisor
        factors.append(divisor)
    return factors

def main():
    number = int(input("Number: "))
    factors = division(number)
    if len(factors) == 1:
        print(factors[0], " is a prime number")
    else:
        print("Factors of the number ", number,": ", str(factors)[1:-1] )

main()
