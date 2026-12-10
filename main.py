from core.system import show_system_info
from core.cpu import show_cpu_info
from core.memory import show_memory_info
from core.processes import show_top_processes
from core.storage import show_storage_info
from core.diagnostics import run_diagnostics
from core.processes import show_top_processes

def main():
    print("==============================")
    print("       SystemLens v0.2.0")
    print("==============================")

    show_system_info()
    show_cpu_info()

    ram = show_memory_info()
    disk = show_storage_info()

    run_diagnostics(ram, disk)
    show_top_processes()


if __name__ == "__main__":
    main()
