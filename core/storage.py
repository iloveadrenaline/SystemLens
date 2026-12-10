import psutil



def show_storage_info():
    disk = psutil.disk_usage('C:\\')

    print("\n[STORAGE]")
    print(f"Total storage: {disk.total / (1024 ** 3):.2f} GB")
    print(f"Used storage: {disk.used / (1024 ** 3):.2f} GB")
    print(f"Free storage: {disk.free / (1024 ** 3):.2f} GB")
    print(f"Storage usage: {disk.percent}%")

    return disk