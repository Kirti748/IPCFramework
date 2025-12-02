from multiprocessing import Process, Pipe, Queue
from multiprocessing.shared_memory import SharedMemory

from pipe_comm import pipe_child
from queue_comm import queue_child
from shm_comm import write_shared, read_shared
def main():
    print("Running Python IPC Framework...")

    # PIPE
    parent_conn, child_conn = Pipe()
    p1 = Process(target=pipe_child, args=(child_conn,))
    p1.start()
    print("[PIPE] Parent received:", parent_conn.recv())
    p1.join()

    # QUEUE
    q = Queue()
    p2 = Process(target=queue_child, args=(q,))
    p2.start()
    print("[QUEUE] Received:", q.get())
    p2.join()

    # SHARED MEMORY
    shm = SharedMemory(create=True, size=64)

    p3 = Process(target=write_shared, args=(shm,))
    p3.start()
    p3.join()

    print("[SHM] Shared memory says:", read_shared(shm))

    shm.close()
    shm.unlink()

if __name__ == "__main__":
    main()
