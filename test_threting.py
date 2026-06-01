import time
from threading import Thread, enumerate

def start():
	print("есть запуск")
	time.sleep(100)
	print("запуск закончен")



thread1 = Thread(target=start)
thread1.setName(1)
thread1.start()
thread2 = Thread(target=start)
thread2.setName(2)
thread2.start()
thread3 = Thread(target=start)
thread3.setName(3)
thread3.start()
thread4 = Thread(target=start)
thread4.setName(4)
thread4.start()
thread5 = Thread(target=start)
thread5.setName(5)
thread5.start()
thread6 = Thread(target=start)
thread6.setName(6)
thread6.start()
thread7 = Thread(target=start)
thread7.setName(7)
thread7.start()
threading = enumerate()
for thread in threading:
	if thread.getName() == 1:
		thread.
print(threading)
