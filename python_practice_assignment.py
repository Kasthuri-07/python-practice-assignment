# %% Problem 1: Fibonacci Series (Iterative & Recursive)
def fibonacci_iterative(n):
    a, b = 0, 1
    series = []
    for _ in range(n):
        series.append(a)
        a, b = b, a + b
    return series


def fibonacci_recursive(n, a=0, b=1, series=None):
    if series is None:
        series = []
    if len(series) == n:
        return series
    series.append(a)
    return fibonacci_recursive(n, b, a + b, series)


print("Fibonacci (Iterative):", fibonacci_iterative(10))
print("Fibonacci (Recursive):", fibonacci_recursive(10))


# %% Problem 2: Palindrome Check (String or Number)
def is_palindrome(value):
    text = str(value)
    return text == text[::-1]


print("Is 'madam' a palindrome?", is_palindrome("madam"))
print("Is 121 a palindrome?", is_palindrome(121))
print("Is 'hello' a palindrome?", is_palindrome("hello"))


# %% Problem 3: Factorial (Iterative & Recursive)
def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


print("Factorial of 5 (Iterative):", factorial_iterative(5))
print("Factorial of 5 (Recursive):", factorial_recursive(5))


# %% Problem 4: Prime Check + All Primes from 1 to 100
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def primes_up_to_100():
    return [num for num in range(1, 101) if is_prime(num)]


print("Is 17 prime?", is_prime(17))
print("Primes between 1 and 100:", primes_up_to_100())


# %% Problem 5: Armstrong Number Check
def is_armstrong(n):
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == n


print("Is 153 an Armstrong number?", is_armstrong(153))
print("Is 123 an Armstrong number?", is_armstrong(123))


# %% Problem 6: Reverse a Number & Sum of its Digits
def reverse_number(n):
    reversed_num = 0
    temp = n
    while temp > 0:
        digit = temp % 10
        reversed_num = reversed_num * 10 + digit
        temp //= 10
    return reversed_num


def sum_of_digits(n):
    total = 0
    temp = n
    while temp > 0:
        total += temp % 10
        temp //= 10
    return total


print("Reverse of 1234:", reverse_number(1234))
print("Sum of digits of 1234:", sum_of_digits(1234))


# %% Problem 7: Find the Second Largest Number in a List
def second_largest(numbers):
    unique_nums = list(set(numbers))
    unique_nums.sort()
    if len(unique_nums) < 2:
        return None
    return unique_nums[-2]


print("Second largest in [10, 45, 22, 45, 8]:", second_largest([10, 45, 22, 45, 8]))


# %% Problem 8: Count Vowels and Consonants in a String
def count_vowels_consonants(text):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonant_count = 0
    for ch in text:
        if ch.isalpha():
            if ch in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    return vowel_count, consonant_count


v, c = count_vowels_consonants("Hello World")
print(f"Vowels: {v}, Consonants: {c} (in 'Hello World')")


# %% Problem 9: Find the Missing Number (1 to N)
def find_missing_number(numbers, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(numbers)
    return expected_sum - actual_sum


print("Missing number in [1,2,4,5,6] (N=6):", find_missing_number([1, 2, 4, 5, 6], 6))


# %% Problem 10: Check if Two Strings are Anagrams
def is_anagram(str1, str2):
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    return sorted(str1) == sorted(str2)


print("Are 'listen' and 'silent' anagrams?", is_anagram("listen", "silent"))
print("Are 'hello' and 'world' anagrams?", is_anagram("hello", "world"))
