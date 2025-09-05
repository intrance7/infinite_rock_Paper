import time
import os

def clear_console():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def digital_clock():
    try:
        while True:
            clear_console()
            current_time = time.strftime('%H:%M:%S')
            print(f"🕒  Digital Clock: {current_time}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nClock stopped!")

if __name__ == "__main__":
    digital_clock()
