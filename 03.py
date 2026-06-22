def simple_hash(string):
    
    hash_value = 0
    for char in string:
        hash_value += ord(char)
    return hash_value
print(f"'abc': {simple_hash('abc')}")
print(f"'hello': {simple_hash('hello')}")
print(f"'': {simple_hash('')}")
print(f"'A': {simple_hash('A')}")
print(f"'Python': {simple_hash('Python')}")
