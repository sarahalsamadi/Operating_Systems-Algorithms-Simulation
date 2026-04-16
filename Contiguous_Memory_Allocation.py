# برنامج لمحاكاة تقنيات تخصيص الذاكرة المتجاورة
# First Fit - Best Fit - Worst Fit

def first_fit(blocks, processes):
    allocation = [-1] * len(processes)  # مصفوفة لحفظ أي بلوك أخذته العملية
    for i, p in enumerate(processes):   # مر على كل عملية
        for j, b in enumerate(blocks):  # مر على كل بلوك
            if b >= p:                  # إذا البلوك يكفي العملية
                allocation[i] = j       # سجل إن العملية تخصّصت في هذا البلوك
                blocks[j] -= p          # خصم حجم العملية من حجم البلوك
                break                   # توقف وخذ أول بلوك فقط
    return allocation

def best_fit(blocks, processes):
    allocation = [-1] * len(processes)
    for i, p in enumerate(processes):
        best_idx = -1
        for j, b in enumerate(blocks):
            if b >= p:  # إذا البلوك يكفي العملية
                if best_idx == -1 or b < blocks[best_idx]:
                    best_idx = j  # اختَر أصغر بلوك مناسب
        if best_idx != -1:
            allocation[i] = best_idx
            blocks[best_idx] -= p
    return allocation

def worst_fit(blocks, processes):
    allocation = [-1] * len(processes)
    for i, p in enumerate(processes):
        worst_idx = -1
        for j, b in enumerate(blocks):
            if b >= p:  # إذا البلوك يكفي العملية
                if worst_idx == -1 or b > blocks[worst_idx]:
                    worst_idx = j  # اختَر أكبر بلوك مناسب
        if worst_idx != -1:
            allocation[i] = worst_idx
            blocks[worst_idx] -= p
    return allocation

def print_result(method, allocation, processes, blocks):
    print(f"\n--- {method} ---")
    for i, a in enumerate(allocation):
        if a != -1:
            print(f"العملية {i+1} (الحجم {processes[i]}) -> البلوك {a+1}")
        else:
            print(f"العملية {i+1} (الحجم {processes[i]}) -> لم يتم تخصيصها")
    print("حالة الذاكرة بعد التخصيص:", blocks)


if __name__ == "__main__":
    # إدخال البلوكات
    n_blocks = int(input("أدخل عدد البلوكات: "))
    memory_blocks = []
    for i in range(n_blocks):
        size = int(input(f"أدخل حجم البلوك {i+1}: "))
        memory_blocks.append(size)

    # إدخال العمليات
    n_processes = int(input("\nأدخل عدد العمليات: "))
    processes = []
    for i in range(n_processes):
        size = int(input(f"أدخل حجم العملية {i+1}: "))
        processes.append(size)

    # تشغيل الخوارزميات
    print_result("First Fit (أول ملائم)", first_fit(memory_blocks.copy(), processes), processes, memory_blocks.copy())
    print_result("Best Fit (أفضل ملائم)", best_fit(memory_blocks.copy(), processes), processes, memory_blocks.copy())
    print_result("Worst Fit (أسوأ ملائم)", worst_fit(memory_blocks.copy(), processes), processes, memory_blocks.copy())