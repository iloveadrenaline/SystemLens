import platform


def show_system_info():
    print("\n[SYSTEM]")
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Architecture: {platform.machine()}")