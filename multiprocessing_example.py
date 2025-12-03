import multiprocessing
import os

def whoami(what):
    print("Process %s says: %s" % (os.getpid(), what))

#you have to change the file name to main.py and include the following code:
# if __name__ == "__main__":
    whoami("This is main process of the program")

    #use the multiprocessing module to spawn processes in a for loop.  To do this we have to tie multiprocessing to another function (whoami())
    for i in range(4):
        p = multiprocessing.Process(target=whoami,
                                    args=("I am function %s" % i, ))
        p.start()