class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]

    def _hash(self, key):
        if isinstance(key, str):
            return hash(key) % self.size
        else:
            return key % self.size

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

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
                return True
        return False

    def __str__(self):
        
        result = []
        for i, bucket in enumerate(self.table):
            result.append(f"{i}: {bucket}")
        return "\n".join(result)
ht = HashTable(5)

ht.insert("apple", 10)
ht.insert("banana", 20)
ht.insert(3, "three")
ht.insert("cherry", 30)

print("Состояние таблицы после вставок:")
print(ht)

print(f"\nПоиск 'apple': {ht.search('apple')}") 
print(f"Поиск 'banana': {ht.search('banana')}") 
print(f"Поиск 3: {ht.search(3)}")  
print(f"Поиск 'grape': {ht.search('grape')}")  

print(f"\nУдаление 'banana': {ht.delete('banana')}") 
print(f"Поиск 'banana' после удаления: {ht.search('banana')}")  

print("\nСостояние таблицы после удаления:")
print(ht)
