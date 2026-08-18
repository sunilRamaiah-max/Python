# operator precedence - highest to lowest
# 1. ()                        parentheses
# 2. **                        exponent           (right to left!)
# 3. -x, +x                    unary minus/plus
# 4. *, /, //, %               multiply, divide, floor divide, modulus
# 5. +, -                      add, subtract
# 6. <, <=, >, >=, ==, !=      comparisons
# 7. not
# 8. and 
# 9. or 
# same level -> left to right (except ** which goes right to left)

# age = 30
# friends = 5

num1 = 30
num2 = 45

# arithmetic (+,-,*,/,//,%,**)
# comparisions (<,>,<=,>=,==, !=)

# print(num1 > num2) #False
# print(num1 < num2) #True
# print(num1 >= num2) #False
# print(num1 <= num2) #True
# print(num1 == num2) #False
# print(num1 != num2) #True

# example 1
# print(10 + 20 % 3 * 5 // 2 ** 1 < 20)
# print(10**2**3)
# 2 ** 1     -> 2      (** first)
# 20 % 3     -> 2      (%, *, // are same level, so left to right)
# 2 * 5      -> 10
# 10 // 2    -> 5
# 10 + 5     -> 15     (+ after all of the above)
# 15 < 20    -> True   (comparison is last)


# example 2 - ** is right to left, and unary minus is weaker than **
# print(2 ** 3 ** 2 - 10 * 2)
# 3 ** 2     -> 9      (right side first, NOT (2**3)**2)
# 2 ** 9     -> 512
# 10 * 2     -> 20     (* before -)
# 512 - 20   -> 492

# print(-3 ** 2)
# -9  because ** runs before the minus  ->  -(3 ** 2)
# print((-3) ** 2)
# 9   parentheses force the minus to apply first


# example 3 - arithmetic, then comparison, then not / and / or
# print(10 + 5 > 12 and 20 / 4 != 5 or not 3 ** 2 == 9)
# step 1 arithmetic:  15 > 12 and 5.0 != 5 or not 9 == 9
# step 2 comparison:  True    and False    or not True
# step 3 not:         True    and False    or False
# step 4 and:         False                or False
# step 5 or:          False 