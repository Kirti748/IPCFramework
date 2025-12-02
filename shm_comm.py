from multiprocessing.shared_memory import SharedMemory

def write_shared(shm: SharedMemory):
    msg = b"Hello from shared memory!!!"
    shm.buf[:len(msg)] = msg

def read_shared(shm: SharedMemory):
    data = bytes(shm.buf[:64]).rstrip(b"\x00")
    return data.decode()
