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

  try:
    while(True):
      message=input()
      r.send_message(message)
  except:
    print(traceback.format_exc())
    
  r.go_to_foetus_pos()
  r.disable_motors()

if __name__ == "__main__":
  main()