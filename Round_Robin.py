# خوارزمية Round Robin بالبايثون

def round_robin(process,burst_time,q):
    num = len(processes)
    waiting_time = [0] * num
    turnaround_time = [0] * num
    remaining_burst = burst_time.copy()

    time = 0  # الوقت الحالي

    # نستمر حتى تنتهي كل العمليات
    while True:
        done = True
        for i in range(num):
            if remaining_burst[i] > 0:
                done = False  
                if remaining_burst[i] > q:
                    time += q
                    remaining_burst[i] -= q
                else:
                    time += remaining_burst[i]
                    waiting_time[i] = time - burst_time[i]
                    remaining_burst[i] = 0

        if done:
            break
    # حساب وقت الإنهاء لكل عملية

    for i in range(num):
        turnaround_time[i] = burst_time[i] + waiting_time[i]
    
    # طباعة النتائج
    print("Process \tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(num):
        print(f"   {processes[i]}\t\t{burst_time[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")

    print("\nAverage Waiting Time =", sum(waiting_time)/num)
    print("Average Turnaround Time =", sum(turnaround_time)/num)

processes = ['P1', 'P2', 'P3']
burst_time = [33, 4, 2]
q = 4

round_robin(processes, burst_time, q)