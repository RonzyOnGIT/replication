from multiprocessing import Process
import os
import time
from datetime import datetime


def f(name):
    print('hello', name)
    time.sleep(2)

# if its truly concurrent, then it should only take 2 seconds, otherwise should be 4 seconds
if __name__ == '__main__':

    processes = []

    p = Process(target=f, args=('nick',))
    p2 = Process(target=f, args=('jones',))

    processes.append(p)
    processes.append(p2)
    
    for i in range(2):
        processes[i].start()

    for i in range(2):
        processes[i].join()







