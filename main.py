import sys
sys.path.append('../galatae-api/')
from robot import Robot
from threading import Thread

r=Robot(False)

def print_serial_messages():
  while(True):
    print(r._wait_for_message())

def main():
  thread=Thread(target=print_serial_messages)
  thread.start()

  while(True):
    message=input()
    r.send_message(message)

if __name__ == "__main__":
  main()