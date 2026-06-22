def simple_hash(string):
    hash_value = 0
    for char in string:
        hash_value += ord(char)
    return hash_value
class StringHashDict:
    def __init__(self):
        self.data = {}

    def add(self, string):
        if string in self.data:
            print(f"Строка '{string}' уже существует.")
            return False
        hash_value = simple_hash(string)
        self.data[string] = hash_value
        print(f"Добавлена: '{string}' → хеш {hash_value}")
        return True

    def search(self, string):
        if string in self.data:
            hash_value = self.data[string]
            print(f"Найдено: '{string}' → хеш {hash_value}")
            return hash_value
        else:
            print(f"Строка '{string}' не найдена.")
            return None

    def display(self):
        print("\nТекущее содержимое словаря:")
        for string, hash_val in self.data.items():
            print(f"  '{string}' → {hash_val}")

print("\n=== КЛАССОВЫЙ ПОДХОД ===")
my_dict = StringHashDict()

my_dict.add("apple")
my_dict.add("banana")
my_dict.add("cherry")
my_dict.add("apple") 

my_dict.search("banana")
my_dict.search("grape")

my_dict.display()
