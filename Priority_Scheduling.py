# خوارزمية Priority Scheduling (Non-preemptive)

def priority_scheduling(processes, burst_time, priority):
    n = len(processes)

    # نرتب العمليات حسب الأولوية (الأصغر أولوية أعلى)
    sorted_processes = sorted(zip(processes, burst_time, priority), key=lambda x: x[2])

    waiting_time = [0] * n
    turnaround_time = [0] * n

    # نحسب وقت الانتظار
    waiting_time[0] = 0
    for i in range(1, n):
        waiting_time[i] = waiting_time[i-1] + sorted_processes[i-1][1]

    # نحسب وقت الإنهاء
    for i in range(n):
        turnaround_time[i] = sorted_processes[i][1] + waiting_time[i]

    # نطبع الجدول
    print("Process | Burst Time | Priority | Waiting Time | Turnaround Time")
    for i in range(n):
        print(f"   {sorted_processes[i][0]}     |     {sorted_processes[i][1]}      |    {sorted_processes[i][2]}     |      {waiting_time[i]}       |        {turnaround_time[i]}")

    # المتوسطات
    print("\nAverage Waiting Time =", sum(waiting_time)/n)
    print("Average Turnaround Time =", sum(turnaround_time)/n)


# مثال
processes = ['P1', 'P2', 'P3', 'P4']
burst_time = [10, 1, 2, 1]
priority = [3, 1, 4, 2]

priority_scheduling(processes, burst_time, priority)