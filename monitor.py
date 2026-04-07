import psutil
import time
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()
    
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    
    print("===== SYSTEM MONITOR =====")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory.percent}%")
    print(f"Total Memory: {round(memory.total / (1024**3), 2)} GB")
    print(f"Available Memory: {round(memory.available / (1024**3), 2)} GB")
    
    time.sleep(2)