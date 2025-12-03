import multiprocessing as mp

#create the washer of dishes
def washer(dishes, output):
    for dish in dishes:
        print("Washing", dish, "dish")
        output.put(dish)

def dryer(input):
    while True:
        dish = input.get()
        print("Drying", dish, "dish")
        input.task_done()

# if __name__ == '__main__':
    #create a joinable queue - joinable queue can join multiple functions together to manipulate it
    dish_queue = mp.JoinableQueue()
    #this seems almost like the reverse, but remember the dryers job is to wait until a dish has been washed, and then they dry it
    #we will start the dryer process in the background and have it constantly 'on' and waiting
    #as soon as a dish is washed then the dryer can begin to dry the dish
    dryer_proc = mp.Process(target=dryer, args=(dish_queue,))
    #turn on the dryer process to wait for a washed dish
    dryer_proc.daemon = True
    dryer_proc.start()

    #give us a list of dishes to wash
    dishes = ['salad','bread','entree','desert']
    washer(dishes,dish_queue)
    #join the process together
    dish_queue.join()

