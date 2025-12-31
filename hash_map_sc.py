# Course: CS261 - Data Structures
# Assignment: 6 HashMap (Portfolio Assignment) Part 1
# Due Date: 12/04/2025
# Description: Hashmap Data Structure Implementation With
# Separate Chaining Methodology

from a6_include import (DynamicArray, LinkedList,
                        hash_function_1, hash_function_2, HashEntry)


class HashMap:
    def __init__(self,
                 capacity: int = 11,
                 function: callable = hash_function_1) -> None:
        """
        Initialize new HashMap that uses
        separate chaining for collision resolution
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        self._buckets = DynamicArray()

        # capacity must be a prime number
        self._capacity = self._next_prime(capacity)
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())

        self._hash_function = function
        self._size = 0

    def __str__(self) -> str:
        """
        Override string method to provide more readable output
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        out = ''
        for i in range(self._buckets.length()):
            out += str(i) + ': ' + str(self._buckets[i]) + '\n'
        return out

    def _next_prime(self, capacity: int) -> int:
        """
        Increment from given number and the find the closest prime number
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity % 2 == 0:
            capacity += 1

        while not self._is_prime(capacity):
            capacity += 2

        return capacity

    @staticmethod
    def _is_prime(capacity: int) -> bool:
        """
        Determine if given integer is a prime number and return boolean
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        if capacity == 2 or capacity == 3:
            return True

        if capacity == 1 or capacity % 2 == 0:
            return False

        factor = 3
        while factor ** 2 <= capacity:
            if capacity % factor == 0:
                return False
            factor += 2

        return True

    def get_size(self) -> int:
        """
        Return size of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._size

    def get_capacity(self) -> int:
        """
        Return capacity of map
        DO NOT CHANGE THIS METHOD IN ANY WAY
        """
        return self._capacity

    # ------------------------------------------------------------------ #

    def put(self, key: str, value: object) -> None:
        """
        Input: str, object
        Rerun: None

        Updates a key/value pair in the hashmap. If key already exists, replace
        value with new value. If doesn't exist, add it.

        If load factor on call is >= 1.0, table size doubles capacity.
        """

        if self.table_load() >= 1.0:
            self.resize_table(2 * self._capacity)

        hash_index = self._hash_function(key) % self._capacity

        # Check if key/val exists, if yes replace value, otherwise insert it
        kvp = self._buckets[hash_index].contains(key)
        if kvp:
            kvp.value = value
        else:
            self._buckets[hash_index].insert(key, value)
            self._size += 1


    def resize_table(self, new_capacity: int) -> None:
        """
        Input: int
        Return: None

        Changes the capacity of the underlying table. All existing key/val pairs
        are put into the new table - rehashed for new size.
        """

        if new_capacity < 1:
            return

        # Check if new capacity is prime
        if not HashMap._is_prime(new_capacity):
            new_capacity = self._next_prime(new_capacity)

        all_kvp = self.get_keys_and_values()

        # Empty map and reset with new capacity
        self._capacity = new_capacity
        self.clear()

        # Rehash into new capacity/empty map
        for index in range(all_kvp.length()):
            key, value = all_kvp[index]
            self.put(key, value)


    def table_load(self) -> float:
        """
        Input: None
        Return: float

        Calculates and returns the current hash table's load factor
        """
        load_factor = self.get_size() / self.get_capacity()

        return load_factor

    def empty_buckets(self) -> int:
        """
        Input: None
        Return: int

        Returns the number of empty buckets in the Hash Table
        """
        empty_count = 0
        for index in range(self._capacity):
            if self._buckets[index].length() == 0:
                empty_count += 1

        return empty_count

    def get(self, key: str) -> object:
        """
        Input: str
        Return: object

        Returns the value associated with the key. If key is non-existent,
        returns None.
        """

        hash_index = self._hash_function(key) % self.get_capacity()

        bucket_list = self._buckets[hash_index]

        node = bucket_list.contains(key)
        if node is not None:
            return node.value

        return None

    def contains_key(self, key: str) -> bool:
        """
        Input: str
        Return: bool

        Returns True if the given key is in the hashmap, otherwise False.
        """

        hash_index = self._hash_function(key) % self.get_capacity()

        bucket_list = self._buckets[hash_index]

        node = bucket_list.contains(key)

        if node is not None:
            return True

        return False

    def remove(self, key: str) -> None:
        """
        Input: str
        Output: None

        Removes the key and its value from the hash map. If key not in
        hash map, return.
        """

        hash_index = self._hash_function(key) % self._capacity

        if self._buckets[hash_index].remove(key):
            self._size -= 1


    def get_keys_and_values(self) -> DynamicArray:
        """
        Input: None
        Return: DynamicArray

        Returns a dynamic array where each index contains a tuple of key/val
        pairs stored in the hashmap.
        """
        keys_and_vals = DynamicArray()

        for i in range(self.get_capacity()):
            current_bucket = self._buckets[i]
            for node in current_bucket:
                keys_and_vals.append((node.key, node.value))

        return keys_and_vals


    def clear(self) -> None:
        """
        Input: None
        Return: None

        Clears the contents of the hashmap. It does not change the underlying
        hash tabel capacity.
        """

        self._buckets = DynamicArray()
        for _ in range(self._capacity):
            self._buckets.append(LinkedList())
        self._size = 0


def find_mode(da: DynamicArray) -> tuple[DynamicArray, int]:
    """
    Input: Dynamic Array
    Return: tuple

    Receives a dynamic array and returns an array of all the most frequently
    occurring elements and the frequency in which they occur.

    If more than 1 value with the highest freq, all values at that freq will be
    included in the array.
    """

    # Put all da strings in map and their count
    max_freq = 1
    map = HashMap()
    for index in range(da.length()):
        key = da[index]
        if map.contains_key(key):
            value = map.get(key)
            value += 1
            if value > max_freq:
                max_freq = value
            map.put(key, value)
        else:
            map.put(key, 1)

    # Look through map to find all keys with highest freq and add to result
    modes = DynamicArray()
    all_kvp = map.get_keys_and_values()
    for index in range(all_kvp.length()):
        if all_kvp[index][1] == max_freq:
            modes.append(all_kvp[index][0])

    return modes, max_freq


# ------------------- BASIC TESTING ---------------------------------------- #


if __name__ == "__main__":

    print('\nPDF - put example 1')
    print('-------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('str' + str(i), i * 100)
        if i % 25 == 24:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - put example 2')
    print('-------------------')
    m = HashMap(41, hash_function_2)
    for i in range(50):
        m.put('str' + str(i // 3), i * 100)
        if i % 10 == 9:
            print(m.empty_buckets(), round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - resize example 1')
    print('----------------------')
    m = HashMap(20, hash_function_1)
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))
    m.resize_table(30)
    print(m.get_size(), m.get_capacity(), m.get('key1'), m.contains_key('key1'))

    print('\nPDF - resize example 2')
    print('----------------------')
    m = HashMap(75, hash_function_2)
    keys = [i for i in range(1, 1000, 13)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())

    for capacity in range(111, 1000, 117):
        m.resize_table(capacity)

        m.put('some key', 'some value')
        result = m.contains_key('some key')
        m.remove('some key')

        for key in keys:
            # all inserted keys must be present
            result &= m.contains_key(str(key))
            # NOT inserted keys must be absent
            result &= not m.contains_key(str(key + 1))
        print(capacity, result, m.get_size(), m.get_capacity(), round(m.table_load(), 2))

    print('\nPDF - table_load example 1')
    print('--------------------------')
    m = HashMap(101, hash_function_1)
    print(round(m.table_load(), 2))
    m.put('key1', 10)
    print(round(m.table_load(), 2))
    m.put('key2', 20)
    print(round(m.table_load(), 2))
    m.put('key1', 30)
    print(round(m.table_load(), 2))

    print('\nPDF - table_load example 2')
    print('--------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(50):
        m.put('key' + str(i), i * 100)
        if i % 10 == 0:
            print(round(m.table_load(), 2), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 1')
    print('-----------------------------')
    m = HashMap(101, hash_function_1)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key1', 30)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())
    m.put('key4', 40)
    print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - empty_buckets example 2')
    print('-----------------------------')
    m = HashMap(53, hash_function_1)
    for i in range(150):
        m.put('key' + str(i), i * 100)
        if i % 30 == 0:
            print(m.empty_buckets(), m.get_size(), m.get_capacity())

    print('\nPDF - get example 1')
    print('-------------------')
    m = HashMap(31, hash_function_1)
    print(m.get('key'))
    m.put('key1', 10)
    print(m.get('key1'))

    print('\nPDF - get example 2')
    print('-------------------')
    m = HashMap(151, hash_function_2)
    for i in range(200, 300, 7):
        m.put(str(i), i * 10)
    print(m.get_size(), m.get_capacity())
    for i in range(200, 300, 21):
        print(i, m.get(str(i)), m.get(str(i)) == i * 10)
        print(i + 1, m.get(str(i + 1)), m.get(str(i + 1)) == (i + 1) * 10)

    print('\nPDF - contains_key example 1')
    print('----------------------------')
    m = HashMap(53, hash_function_1)
    print(m.contains_key('key1'))
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key3', 30)
    print(m.contains_key('key1'))
    print(m.contains_key('key4'))
    print(m.contains_key('key2'))
    print(m.contains_key('key3'))
    m.remove('key3')
    print(m.contains_key('key3'))

    print('\nPDF - contains_key example 2')
    print('----------------------------')
    m = HashMap(79, hash_function_2)
    keys = [i for i in range(1, 1000, 20)]
    for key in keys:
        m.put(str(key), key * 42)
    print(m.get_size(), m.get_capacity())
    result = True
    for key in keys:
        # all inserted keys must be present
        result &= m.contains_key(str(key))
        # NOT inserted keys must be absent
        result &= not m.contains_key(str(key + 1))
    print(result)

    print('\nPDF - remove example 1')
    print('----------------------')
    m = HashMap(53, hash_function_1)
    print(m.get('key1'))
    m.put('key1', 10)
    print(m.get('key1'))
    m.remove('key1')
    print(m.get('key1'))
    m.remove('key4')

    print('\nPDF - get_keys_and_values example 1')
    print('------------------------')
    m = HashMap(11, hash_function_2)
    for i in range(1, 6):
        m.put(str(i), str(i * 10))
    print(m.get_keys_and_values())

    m.put('20', '200')
    m.remove('1')
    m.resize_table(2)
    print(m.get_keys_and_values())

    print('\nPDF - clear example 1')
    print('---------------------')
    m = HashMap(101, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    m.put('key2', 20)
    m.put('key1', 30)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - clear example 2')
    print('---------------------')
    m = HashMap(53, hash_function_1)
    print(m.get_size(), m.get_capacity())
    m.put('key1', 10)
    print(m.get_size(), m.get_capacity())
    m.put('key2', 20)
    print(m.get_size(), m.get_capacity())
    m.resize_table(100)
    print(m.get_size(), m.get_capacity())
    m.clear()
    print(m.get_size(), m.get_capacity())

    print('\nPDF - find_mode example 1')
    print('-----------------------------')
    da = DynamicArray(['apple', 'apple', 'grape', 'melon', 'peach'])
    mode, frequency = find_mode(da)
    print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}')

    print('\nPDF - find_mode example 2')
    print('-----------------------------')
    test_cases = (
        ['Arch', 'Manjaro', 'Manjaro', 'Mint', 'Mint', 'Mint', 'Ubuntu', 'Ubuntu', 'Ubuntu'],
        ['one', 'two', 'three', 'four', 'five'],
        ['2', '4', '2', '6', '8', '4', '1', '3', '4', '5', '7', '3', '3', '2']
    )

    for case in test_cases:
        da = DynamicArray(case)
        mode, frequency = find_mode(da)
        print(f'Input: {da}\nMode : {mode}, Frequency: {frequency}\n')
