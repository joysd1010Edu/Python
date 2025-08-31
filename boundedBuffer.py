import threading
import time
import random
from queue import Queue

buffer = Queue(maxsize=5)

def producer():
    while True:
        item = random.randint(1, 100)
        buffer.put(item)
        print(f"Producer produced {item} | Buffer size: {buffer.qsize()}")
        time.sleep(random.uniform(0.5, 1.5))

def consumer():
    while True:
        item = buffer.get()
        print(f"Consumer consumed {item} | Buffer size: {buffer.qsize()}")
        time.sleep(random.uniform(0.5, 1.5))

t1 = threading.Thread(target=producer)
t2 = threading.Thread(target=consumer)

t1.start()
t2.start()
