import threading
import time

# Dua resource yang diperebutkan
res_A = threading.Lock()
res_B = threading.Lock()

def task_one():
    print("[T1] Memulai proses")

    print("[T1] Mengunci Resource A")
    res_A.acquire()
    print("[T1] Resource A berhasil dikunci")

    time.sleep(1)

    print("[T1] Menunggu Resource B")
    res_B.acquire()
    print("[T1] Resource B berhasil dikunci")

    print("[T1] Critical section berjalan")

    res_B.release()
    res_A.release()

    print("[T1] Selesai")


def task_two():
    print("[T2] Memulai proses")

    print("[T2] Mengunci Resource B")
    res_B.acquire()
    print("[T2] Resource B berhasil dikunci")

    time.sleep(1)

    print("[T2] Menunggu Resource A")
    res_A.acquire()
    print("[T2] Resource A berhasil dikunci")

    print("[T2] Critical section berjalan")

    res_A.release()
    res_B.release()

    print("[T2] Selesai")


def main():
    print("=== DEADLOCK SIMULATION (NRP GANJIL) ===\n")

    th1 = threading.Thread(target=task_one)
    th2 = threading.Thread(target=task_two)

    th1.start()
    th2.start()

    th1.join()
    th2.join()

    print("\nProgram selesai")


if __name__ == "__main__":
    main()