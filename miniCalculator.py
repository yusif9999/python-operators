"""
    Project: Mini Calculator

    To do: Get to know all seven operators
"""

number1 = 17
number2 = 5

print(number1 + number2) # This is an addition operator.

print(number1 - number2) # This is a subtraction operator.

print(number1 * number2) # This is a multiplication operator.

print(number1 / number2) # This is a division operator. However, there is an exceptional case here. Now, normally this result is a decimal value, that is, a float value. Because the number 17 does not divide evenly by the number 5, but if instead of 17 there were a number that divides evenly (e.g. 15), then in the Python programming language this result would still be a float value. Because that is the rule of division in the Python programming language. The result would be 3.0. However, it is not like this in mathematics, of course

print(number1 // number2) # This is a floor division operator and, unlike the normal division operator, it never returns a float value as long as neither of the numbers is a decimal number. So the result is 3, not 3.0 ! The reason the result is 3 is that the number 5 fits into the number 17 3 times: 5+5+5=15 | The number 15 is smaller than the number 17.

print(number1 % number2) # This is a modulo (finding the remainder) operator. It gives the remainder of dividing one number by another. The remainder of dividing the number 17 by the number 5 is 2. But if one number divides evenly by the other, then the result of the modulo operator would be 0. So if number1 were 15 instead of 17, the result would be 0

print(number1 ** number2) # This is an exponentiation (finding the power) operator. So it means the 5th power of 17 (17*17*17*17*17).


# Teacher's question: Only one of the seven results is a float. Which one and why?

# My answer: Of the seven results, only the result 3.4 came out as a float. The reason for this is that, as I explained above, the number 17 does not divide evenly by the number 5. Now, since 17 is a prime number, it can only be divided by 1 and by itself, but if there were, for example, the number 10 instead of the number 17, even though the number 10 divides evenly by the number 5, in the Python programming language the result would still be a float, that is, the result would be 2.0. And the reason for this is that this operation is a division operation.