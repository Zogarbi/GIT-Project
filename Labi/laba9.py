import struct

def create_binary_file(filename, numbers):
    with open(filename, 'wb') as f:
        for num in numbers:
            f.write(struct.pack('i', num)) 

def process_file(filename, K):
    with open(filename, 'rb') as f:
        data = list(struct.iter_unpack('i', f.read()))
        data = [x[0] for x in data] 

    greater_than_K = [x for x in data if x > K]
    mid = len(data) // 2
    new_data = data[:mid] + greater_than_K + data[mid:]

    with open(filename, 'wb') as f: 
        for num in new_data:
            f.write(struct.pack('i', num))

def read_binary_file(filename):
    with open(filename, 'rb') as f:
        data = list(struct.iter_unpack('i', f.read()))
        return [x[0] for x in data]

create_binary_file('data.bin', [3, 12, 5, 20, 7])

process_file('data.bin', K=10)

print("Результат після обробки:", read_binary_file('data.bin'))
