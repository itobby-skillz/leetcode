def is_palindrome_number(num):
    # Negative numbers and numbers ending in zero (except 0 itself) cannot be palindromes
    if num < 0 or (num % 10 == 0 and num != 0):
        return False

    original_num = num
    reversed_num = 0

    # Reverse the number digit by digit
    while num > 0:
        # Extract the last digit and add it to the reversed number
        last_digit = num % 10
        reversed_num = reversed_num * 10 + last_digit

        # Remove the last digit from the original number
        num //= 10

    # Check if the original number matches the reversed number
    return original_num == reversed_num
