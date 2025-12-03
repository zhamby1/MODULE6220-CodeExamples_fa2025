import gevent
from gevent import socket

#create a list of webhosts to grab data from
hosts = ['www.crappytaxidermy.com', 'www.walterpottertaxidermy.com',
    'www.google.com']

#create a list of jobs that spawn a socket/process for every hostname in the hosts list
jobs = [gevent.spawn(gevent.socket.gethostbyname, host) for host in hosts]

#join all the jobs and have them grab as fast as they can as separate processes
gevent.joinall(jobs, timeout=5)

#print off ip address
for job in jobs:
    print(job.value)