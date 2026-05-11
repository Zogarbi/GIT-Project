import struct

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

process_file('data.bin', K=10)
