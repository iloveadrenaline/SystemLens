def run_diagnostics(ram, disk):
    print("\n[DIAGNOSTICS]")

    if ram.percent >= 90:
        print("[CRITICAL] High RAM usage detected!")

    elif ram.percent >= 75:
        print("[WARNING] Moderate RAM usage detected!")

    else:
        print("[OK] RAM usage is within normal limits.")

    if disk.percent >= 90:
        print("[CRITICAL] High storage usage detected!")

    elif disk.percent >= 75:
        print("[WARNING] Moderate storage usage detected!")

    else:
        print("[OK] Storage usage is within normal limits.")