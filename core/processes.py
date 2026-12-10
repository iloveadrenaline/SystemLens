import psutil


def show_top_processes():
    print("\n[TOP MEMORY PROCESSES]")

    processes = []

    for process in psutil.process_iter(
        ["name", "pid", "memory_percent"]
    ):
        processes.append(process.info)

    processes.sort(
        key=lambda p: p["memory_percent"] or 0,
        reverse=True
    )

    for process in processes[:5]:
        print(
            f"{process['name']} | "
            f"PID: {process['pid']} | "
            f"RAM: {process['memory_percent'] or 0:.2f}%"
        )