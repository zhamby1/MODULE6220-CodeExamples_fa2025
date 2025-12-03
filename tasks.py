from invoke import task

#with the task module, I can create decorators that will run when I call it in the command line

@task
def mytime(ctx):
    import time
    now = time.time()
    time_str = time.asctime(time.localtime(now))
    print("Local time is", time_str)