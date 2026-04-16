# خوارزمية جدولة العمليات FIFO (First Come First Served)

# العمليات: [اسم, وقت الوصول, وقت التنفيذ]
processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

# ترتيب العمليات حسب وقت الوصول
processes.sort(key=lambda x: x[1])

n = len(processes)
waiting_time = [0] * n
turnaround_time = [0] * n
completion_time = [0] * n

# الحساب
current_time = 0
for i in range(n):
    name, arrival, burst = processes[i]

    # إذا العملية وصلت بعد الوقت الحالي، ننتظرها
    if current_time < arrival:
        current_time = arrival

    # وقت الانتظار = الوقت الحالي - وقت الوصول
    waiting_time[i] = current_time - arrival

    # وقت الإنهاء = وقت الانتظار + burst
    turnaround_time[i] = waiting_time[i] + burst

    # وقت الإكمال
    completion_time[i] = current_time + burst

    # تحديث الوقت الحالي
    current_time += burst

# الطباعة
print("Process\tArrival\tBurst\tWaiting\tTurnaround\tCompletion")
for i in range(n):
    print(f"{processes[i][0]}\t{processes[i][1]}\t{processes[i][2]}\t"
          f"{waiting_time[i]}\t{turnaround_time[i]}\t\t{completion_time[i]}")

# متوسط الأوقات
avg_waiting = sum(waiting_time) / n
avg_turnaround = sum(turnaround_time) / n

print("\nAverage Waiting Time:", avg_waiting)
print("Average Turnaround Time:", avg_turnaround)