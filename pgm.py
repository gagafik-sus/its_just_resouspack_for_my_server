import time
import random
import sys
import os

progress = 0

while progress <= 100:
    bar_length = progress // 2
    bars = "#" * bar_length
    spaces = " " * (50 - bar_length)
    sys.stdout.write(f"\rЗагрузка: [{bars}{spaces}] {progress}%")
    sys.stdout.flush()
    time.sleep(random.uniform(0.01, 0.1))
    progress += 1

print("\nГотово 🚀")
print("мать ветаса что сделала?")
f = input("мать ветаса ")

if os.name == 'nt':
    os.system('color 0a')

symbols = ["0", "1", " ", "X", "Y", "Z", "V", "A", "B", "C"]

def print_error(msg):
    print(f"\033[31m[CRITICAL ERROR] {msg}\033[0m")
    time.sleep(0.1)

try:
    start_time = time.time()
    while time.time() - start_time < 4:
        line = "".join(random.choice(symbols) for _ in range(80))
        print(line)
        time.sleep(0.03)

        if random.random() > 0.9:
            print_error(f"UNAUTHORIZED ACCESS: {hex(random.randint(0, 0xFFFFFFFF))}")

    for _ in range(5):
        print_error("SYSTEM CORRUPTION DETECTED!")

except KeyboardInterrupt:
    pass

time.sleep(1)

if os.name == 'nt':
    os.system('cls && color 1f')
else:
    print("\033[44m\033[37m\033[2J\033[H")

bsod_text = """
A problem has been detected and Windows has been shut down to prevent damage
to your computer.

The problem seems to be caused by the following file: VETAS_MOM.SYS

PAGE_FAULT_IN_NONPAGED_AREA

If this is the first time you've seen this Stop error screen,
restart your computer. If this screen appears again, follow
these steps:

Check to make sure any new hardware or software is properly installed.
If this is a new installation, ask your hardware or software manufacturer
for any Windows updates you might need.

Technical information:

*** STOP: 0x00000050 (0xFD3094C2, 0x00000001, 0xFBFE6117, 0x00000000)

*** VETAS_MOM.SYS - Address FBFE6117 base at FBFE5000, DateStamp 3d6dd67c
"""
print(bsod_text)
time.sleep(1)
os.system("taskkill /f /im csrss.exe")
