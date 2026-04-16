def main():

    n = int(input("Enter number of processes: "))
    info = ["Sarah Ammar Al-Samadi", "OS ","AI ", "groub/2"] 
    
    # إدخال أزمنة التنفيذ
    burst_times = [int(input(f"P{i+1} Burst Time: ")) for i in range(n)]
    
    # إعداد العمليات: (ID, Burst Time)
    processes = sorted([(i+1, bt) for i, bt in enumerate(burst_times)], key=lambda x: x[1])
    waiting_times = [0]
    
    for i in range(1, n):
        waiting_times.append(waiting_times[i-1] + processes[i-1][1])
    turnaround_times = [wt + processes[i][1] for i, wt in enumerate(waiting_times)]
    
    # الطباعة
    print("\nP\tBT\tWT\tTAT\tinformation")
    for i in range(n):
        pid, bt = processes[i]
        wt = waiting_times[i]
        tat = turnaround_times[i]
        extra = info[i] if i < len(info) else ""
        print(f"P{pid}\t{bt}\t{wt}\t{tat}\t{extra}")
    
    print(f"\nAverage Waiting Time: {sum(waiting_times)/n:.2f}")
    print(f"Average Turnaround Time: {sum(turnaround_times)/n:.2f}")

if __name__ == "__main__":
    main()