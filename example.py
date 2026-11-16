#data types and variable examples
# integer
a = 10
print("a:", a)

# float
b = 3.14
print("b:", b)

# string
c = "Python"
print("c:", c)

# boolean
d = True
print("d:", d)
#type checking examples
print("type of a:", type(a))
print("type of b:", type(b))
print("type of c:", type(c))
print("type of d:", type(d))
# variable example
x = 5
y = "Hello"
print(x)
print(y)
# output the values of the variables
print("x:", x)
print("y:", y)
# demonstrate changing variable values
x = 10
y = "World"
print("x:", x)
print("y:", y)
# demonstrate using variables in expressions
z = x + 5
print("z:", z)
# demonstrate using variables in string concatenation
greeting = y + "!"
print("greeting:", greeting)
# demonstrate using variables in f-strings
message = f"{y}, the value of x is {x}"
print("message:", message)
# demonstrate using variables in boolean expressions
is_x_greater_than_five = x > 5
print("is_x_greater_than_five:", is_x_greater_than_five)
# demonstrate using variables in list operations
numbers = [1, 2, 3]
numbers.append(x)
print("numbers:", numbers)
# demonstrate using variables in dictionary operations
person = {"name": y, "age": x}
print("person:", person)
# demonstrate using variables in set operations
unique_numbers = {1, 2, 3}
unique_numbers.add(x)
print("unique_numbers:", unique_numbers)
# demonstrate using variables in tuple operations
coordinates = (x, 20)
print("coordinates:", coordinates)
# demonstrate using variables in function calls
def print_values(a, b):
    print("a:", a)
    print("b:", b)

print_values(x, y)

# demonstrate using variables in keyword arguments
print_values(a=x, b=y)
# demonstrate using variables in default arguments
def print_values_with_defaults(a=x, b=y):
    print("a:", a)
    print("b:", b)

print_values_with_defaults()
print_values_with_defaults(a=15)
print_values_with_defaults(b="Python")
print_values_with_defaults(a=20, b="Code")
# demonstrate using variables in global scope
def modify_global_variables():
    global x, y
    x = 50
    y = "Global"

modify_global_variables()
print("x:", x)
print("y:", y)
# demonstrate using variables in local scope
def modify_local_variables():
    x = 100
    y = "Local"
    print("x (local):", x)
    print("y (local):", y)

modify_local_variables()
print("x (global):", x)
print("y (global):", y)
# demonstrate using variables in nested functions
def outer_function():
    x = 300
    y = "Outer"

    def inner_function():
        nonlocal x, y
        x = 200
        y = "Nested"
        print("x (nested):", x)
        print("y (nested):", y)

    inner_function()
    print("x (outer):", x)
    print("y (outer):", y)

outer_function()

# demonstrate using variables in class scope
class MyClass:
    class_variable = x

    def __init__(self, instance_variable):
        self.instance_variable = instance_variable

    def print_variables(self):
        print("class_variable:", MyClass.class_variable)
        print("instance_variable:", self.instance_variable)

obj = MyClass(y)
obj.print_variables()
# demonstrate using variables in static methods
class MyClassWithStaticMethod:
    class_variable = x

    @staticmethod
    def print_class_variable():
        print("class_variable (static):", MyClassWithStaticMethod.class_variable)

MyClassWithStaticMethod.print_class_variable()

# demonstrate using variables in class methods
class MyClassWithClassMethod:
    class_variable = x

    @classmethod
    def print_class_variable(cls):
        print("class_variable (class method):", cls.class_variable)

MyClassWithClassMethod.print_class_variable()

# demonstrate using variables in instance methods
class MyClassWithInstanceMethod:
    class_variable = x

    def __init__(self, instance_variable):
        self.instance_variable = instance_variable

    def print_instance_variable(self):
        print("instance_variable (instance method):", self.instance_variable)

obj_instance = MyClassWithInstanceMethod(y)
obj_instance.print_instance_variable()

# demonstrate using variables in property methods
class MyClassWithProperty:
    def __init__(self, value):
        self._value = value

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_value):
        self._value = new_value

obj_property = MyClassWithProperty(y)
print("value (property):", obj_property.value)
obj_property.value = "Updated"
print("value (property after update):", obj_property.value)
#operation with variables
sum_result = a + b
print("sum_result:", sum_result)
concat_result = c + " Programming"
print("concat_result:", concat_result)

# boolean operation
and_result = d and False
print("and_result:", and_result)
or_result = d or False
print("or_result:", or_result)

# not operation
not_result = not d
print("not_result:", not_result)

# comparison operation
equal_result = a == b
print("equal_result:", equal_result)
not_equal_result = a != b
print("not_equal_result:", not_equal_result)
greater_result = a > b
print("greater_result:", greater_result)
less_result = a < b
print("less_result:", less_result)
greater_equal_result = a >= b
print("greater_equal_result:", greater_equal_result)
less_equal_result = a <= b
print("less_equal_result:", less_equal_result)

# membership operation
in_result = c in "Python Programming"
print("in_result:", in_result)
not_in_result = c not in "Python Programming"
print("not_in_result:", not_in_result)

# identity operation
is_result = a is b
print("is_result:", is_result)
is_not_result = a is not b
print("is_not_result:", is_not_result)

# bitwise operation
and_bitwise_result = a & b
print("and_bitwise_result:", and_bitwise_result)
or_bitwise_result = a | b
print("or_bitwise_result:", or_bitwise_result)
xor_bitwise_result = a ^ b
print("xor_bitwise_result:", xor_bitwise_result)
not_bitwise_result = ~a
print("not_bitwise_result:", not_bitwise_result)
left_shift_result = a << 1
print("left_shift_result:", left_shift_result)
right_shift_result = a >> 1
print("right_shift_result:", right_shift_result)

# assignment operation
a += b
print("a after a += b:", a)
a -= b
print("a after a -= b:", a)
a *= b
print("a after a *= b:", a)
a /= b
print("a after a /= b:", a)
a %= b
print("a after a %= b:", a)
a &= b
print("a after a &= b:", a)
a |= b
print("a after a |= b:", a)
a ^= b
print("a after a ^= b:", a)
a <<= 1
print("a after a <<= 1:", a)
a >>= 1
print("a after a >>= 1:", a)
#conditional operation
