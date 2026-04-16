# ==========================
# خوارزمية Banker (تجنب Deadlock)
# ==========================
def is_safe(processes, available, max_need, allocation):
    n = len(processes)
    m = len(available)
    need = [[max_need[i][j] - allocation[i][j] for j in range(m)] for i in range(n)]

    finish = [False] * n
    safe_seq = []
    work = available[:]

    while len(safe_seq) < n:
        allocated = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += allocation[i][j]
                safe_seq.append(processes[i])
                finish[i] = True
                allocated = True
        if not allocated:
            return False, []
    return True, safe_seq


# ==========================
# جدولة الأقراص (Disk Scheduling)
# ==========================

# FCFS
def fcfs(requests, head):
    distance = 0
    order = []
    for r in requests:
        distance += abs(r - head)
        order.append(r)
        head = r
    return distance, order

# SCAN (المصعد)
def scan(requests, head, disk_size, direction="left"):
    distance = 0
    order = []
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    if direction == "left":
        for r in reversed(left):
            distance += abs(r - head)
            order.append(r)
            head = r
        distance += abs(0 - head)
        head = 0
        for r in right:
            distance += abs(r - head)
            order.append(r)
            head = r
    else:
        for r in right:
            distance += abs(r - head)
            order.append(r)
            head = r
        distance += abs((disk_size - 1) - head)
        head = disk_size - 1
        for r in reversed(left):
            distance += abs(r - head)
            order.append(r)
            head = r
    return distance, order

# C-SCAN ترتيب اتوماتيكي لا يمكن التعام مع الاختناق
def c_scan(requests, head, disk_size):
    distance = 0
    order = []
    left = [r for r in requests if r < head]
    right = [r for r in requests if r >= head]

    left.sort()
    right.sort()

    for r in right:
        distance += abs(r - head)
        order.append(r)
        head = r

    # الانتقال للنهاية ثم الرجوع للبداية
    if left:
        distance += abs((disk_size - 1) - head)
        distance += (disk_size - 1)  # من النهاية للبداية
        head = 0

    for r in left:
        distance += abs(r - head)
        order.append(r)
        head = r

    return distance, order


# ==========================
# تشغيل البرنامج
# ==========================
if __name__ == "__main__":

    print("\n=== Banker’s Algorithm (تجنب Deadlock) ===")
    processes = [0, 1, 2, 3, 4]
    available = [3, 3, 2]
    max_need = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3]
    ]
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2]
    ]

    safe, seq = is_safe(processes, available, max_need, allocation)
    if safe:
        print("النظام في حالة آمنة ✅")
        print("ترتيب التنفيذ (Safe Sequence):", seq)
    else:
        print("النظام في حالة غير آمنة ❌ (Deadlock محتمل)")

    print("\n=== Disk Scheduling ===")
    requests = [98, 183, 37, 122, 14, 124, 65, 67]
    head = 53
    disk_size = 200

    d_fcfs, o_fcfs = fcfs(requests, head)
    print("\nFCFS:")
    print("الترتيب:", o_fcfs)
    print("إجمالي حركة الرأس:", d_fcfs)

    d_scan, o_scan = scan(requests, head, disk_size, "left")
    print("\nSCAN:")
    print("الترتيب:", o_scan)
    print("إجمالي حركة الرأس:", d_scan)

    d_cscan, o_cscan = c_scan(requests, head, disk_size)
    print("\nC-SCAN:")
    print("الترتيب:", o_cscan)
    print("إجمالي حركة الرأس:", d_cscan)