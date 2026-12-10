import platform
import psutil

print("==============================")
print("       SystemLens v0.1.0")
print("==============================")

# Operating system information
print("\n[SYSTEM]")
print(f"OS: {platform.system()} {platform.release()}")
print(f"Architecture: {platform.architecture()[0]}")

# CPU information
print("\n[PROCESSOR]")
print(f"CPU: {platform.processor()}")
print(f"Physical cores: {psutil.cpu_count(logical=False)}")
print(f"Logical cores: {psutil.cpu_count(logical=True)}")
print(f"CPU usage: {psutil.cpu_percent(interval=1)}%")

# RAM information
ram = psutil.virtual_memory()

print("\n[MEMORY]")
print(f"Total RAM: {ram.total / (1024 ** 3):.2f} GB")
print(f"Available RAM: {ram.available / (1024 ** 3):.2f} GB")
print("RAM usage: {:.2f}%".format(ram.percent))

# Storage information

disk = psutil.disk_usage('C:\\')

print("\n[STORAGE]")
print(f"Total storage: {disk.total / (1024 ** 3):.2f} GB")
print(f"Used storage: {disk.used / (1024 ** 3):.2f} GB")
print(f"Free storage: {disk.free / (1024 ** 3):.2f} GB")
print(f"Storage usage: {disk.percent}%")

# Basic diagnostics
print("\n[DIAGNOSTICS]")

if ram.percent >= 90:
    print("Warning: High RAM usage detected!")

elif ram.percent >= 75 and ram.percent <= 90:
    print("Warning: Moderate RAM usage detected!")

else:
    print("RAM usage is within normal limits.")

if disk.percent >= 90:
    print("Warning: High storage usage detected!")

elif disk.percent >= 75 and disk.percent <= 90:
    print("Warning: Moderate storage usage detected!")

elif disk.percent < 75:
    print("Storage usage is within normal limits.")

# Process monitoring
print("\n[TOP MEMORY PROCESSES]")

processes = []

for process in psutil.process_iter(['name', 'pid', 'memory_percent']):
    processes.append(process.info)

processes.sort(key=lambda p: p['memory_percent'] or 0, reverse=True)

for process in processes[:5]:
    print(f"Process: {process['name']}, PID: {process['pid']}, Memory Usage: {process['memory_percent']:.2f}%")
