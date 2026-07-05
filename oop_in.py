# class person:
#     name="Roni"
#     age=21
#     occupation="Student"
#     weight=70
#     def info(self):
#         print(f"{self.name} is a {self.occupation}")

# a=person()
# b=person()
# a.name="Souvik"
# a.weight=55
# b.name="Mitu"
# b.weight=65
# # print(a.name,a.weight)
# a.info()
# b.info()

# ##decorator
# def greet(fx):
#     def mfx():
#         print("Good Morning")
#         fx()
#         print("Thanks for using this function")
#     return mfx
# # @greet
# def hello():
#     print("Hello World")

# greet(hello)()           #if we use greet and cover the hello with paranthesis then the program run same 

##getters & setters
class MyClass:
    def __init__(self, value):
        # We prefix the variable with an underscore to show it is intended to be "private"
        self._value = value 
        
    def show(self):
        print(f"Value is {self._value}")
        
    # --- GETTER ---
    # The @property decorator makes this function act exactly like a property/attribute
    @property
    def ten_value(self):
        return 10 * self._value
        
    # --- SETTER ---
    # This lets you safely modify or add rules before changing the property value
    @ten_value.setter
    def ten_value(self, new_value):
        self._value = new_value / 10


# 1. Initialize the object with a value of 10
obj = MyClass(10)

# 2. Testing the Getter
# Note: We do NOT use brackets () to call ten_value because it has the @property decorator!
print("Getter Output:", obj.ten_value)  # Expected output: 100 (10 * 10)

# 3. Testing the Setter
# We assign a new value to it just like a regular variable
obj.ten_value = 67
print("New internal _value after Setter:", obj._value)  # Expected output: 6.7 (67 / 10)


# 4. Show final instance status
obj.show()  # Expected output: Value is 6.7 
