def is_prime(num:int) -> bool:
    cont = 0    
    for i in range(1, num + 1):
        if num % i == 0:
            cont += 1
    if cont < 3:
        return True
    return False

def all_primes(num : int) -> list[int]:
    primes = []
    for i in range(1,num+1):
        if is_prime(i):
            primes.append(i)
    return primes        


def main():
    
    try:
        num = int(input("Please, insert a number: "))
        if num < 0:
            num *= -1
        primes = all_primes(num)    
        text = f'Prime numbers up to {num}:\n'
        for item in primes:
            text += str(item) + ", "
        print(text[:-2])    
   
    except ValueError:
        print("The value entered is not valid")

main()
