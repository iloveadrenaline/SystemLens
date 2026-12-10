import psutil



def show_memory_info():
    ram = psutil.virtual_memory()

    print("\n[MEMORY]")
    print(f"Total RAM: {ram.total / (1024 ** 3):.2f} GB")
    print(f"Available RAM: {ram.available / (1024 ** 3):.2f} GB")
    print("RAM usage: {:.2f}%".format(ram.percent))

    return ram