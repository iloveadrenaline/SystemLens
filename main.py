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
