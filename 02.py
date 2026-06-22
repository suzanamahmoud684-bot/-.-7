class HashTable:
    def __init__(self, size=5):
        self.size = size
        self.table = [[] for _ in range(self.size)]
        self.count = 0  

    def _hash(self, key):
        if isinstance(key, str):
            return hash(key) % self.size
        else:
            return key % self.size

    def insert(self, key, value):
        if self.count >= self.size:
            self.resize()

        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.count += 1

    def search(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        return False

    def resize(self):
        old_table = self.table
        old_size = self.size

        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0  

        print(f"Resize: увеличение размера с {old_size} до {self.size}")

        for bucket in old_table:
            for key, value in bucket:
                self.insert(key, value)  

    def __str__(self):
        result = []
        for i, bucket in enumerate(self.table):
            result.append(f"{i}: {bucket}")
        return "\n".join(result)

    def get_load_factor(self):
        return self.count / self.size
ht = HashTable(5)

print("Начальное состояние таблицы (размер 5):")
print(ht)
print(f"Коэффициент загрузки: {ht.get_load_factor():.2f}")
print("-" * 40)

elements = [
    ("apple", 10),
    ("banana", 20),
    (3, "three"),
    ("cherry", 30),
    ("date", 40),  
    ("elderberry", 50),
    ("fig", 60),
    ("grape", 70),
    ("honeydew", 80),
    ("kiwi", 90)   
]

for key, value in elements:
    print(f"Вставка: {key} -> {value}")
    ht.insert(key, value)
    print(f"Текущий размер: {ht.size}, элементов: {ht.count}, загрузка: {ht.get_load_factor():.2f}")
    
    if ht.size > 5:  
        print("Текущее состояние таблицы:")
        print(ht)
    print("-" * 40)

print("\nПроверка поиска после всех вставок:")
print(f"Поиск 'apple': {ht.search('apple')}")
print(f"Поиск 3: {ht.search(3)}")
print(f"Поиск 'kiwi': {ht.search('kiwi')}")

print(f"\nУдаление 'banana': {ht.delete('banana')}")
print(f"Поиск 'banana' после удаления: {ht.search('banana')}")

print(f"\nФинальное состояние таблицы (размер {ht.size}):")
print(ht)
print(f"Финальный коэффициент загрузки: {ht.get_load_factor():.2f}")
