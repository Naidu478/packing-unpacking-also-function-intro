def pack_data(args):
    return sum(args)
print(pack_data((10,20,30,40)))


def pack_data(numbers):
    
    return sum(numbers)


args = (10, 20, 30, 40)
print("Sum:", pack_data(args))  

def pack_data(numbers):
    return sum(numbers)


def unpack_data(data_tuple):
   
    for element in data_tuple:
        print(element)


def process_data(*args):
   
    packed = tuple(args)   
    print("Packed tuple:", packed)
    print("Unpacked values:")
    unpack_data(packed)

process_data(10, 20, 30, 40)


print("Sum:", pack_data((10, 20, 30, 40)))




