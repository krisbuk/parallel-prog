import matplotlib.pyplot as plt
import numpy as np

# Данные замеров View 1 (финальная версия с чередованием строк)
threads = [2, 3, 4, 5, 6, 7, 8, 16]
speedup_view1 = [1.95, 2.83, 3.84, 4.57, 5.68, 4.92, 5.58, 4.67]

# Данные замеров View 2
threads_v2 = [8, 16]
speedup_view2 = [5.08, 4.80]

# Идеальное линейное ускорение (ограничено 8 выделенными vCPU)
ideal_threads = [1, 2, 3, 4, 5, 6, 7, 8]
ideal_speedup = [1, 2, 3, 4, 5, 6, 7, 8]

plt.figure(figsize=(10, 6), dpi=150)

# Построение линий
plt.plot(ideal_threads, ideal_speedup, '--', color='gray', linewidth=1.5, label='Идеальное линейное ускорение (до 8 vCPU)')
plt.plot(threads, speedup_view1, marker='o', linewidth=2.5, markersize=8, color='#2563eb', label='View 1 (чередование строк)')
plt.plot(threads_v2, speedup_view2, marker='s', linewidth=2.5, markersize=8, color='#dc2626', label='View 2 (66x zoom)')

# Подписи значений над точками
for x, y in zip(threads, speedup_view1):
    plt.annotate(f'{y:.2f}x', (x, y), textcoords="offset points", xytext=(0, 8), ha='center', fontsize=9, fontweight='bold', color='#1e40af')

for x, y in zip(threads_v2, speedup_view2):
    plt.annotate(f'{y:.2f}x', (x, y), textcoords="offset points", xytext=(0, -15), ha='center', fontsize=9, fontweight='bold', color='#991b1b')

plt.title('Ускорение генерации фрактала Мандельброта (VirtualBox, 8 vCPU)', fontsize=13, fontweight='bold', pad=15)
plt.xlabel('Количество потоков (Threads)', fontsize=11)
plt.ylabel('Ускорение (Speedup, раз)', fontsize=11)
plt.xticks([1, 2, 3, 4, 5, 6, 7, 8, 16])
plt.yticks(np.arange(0, 9, 1))
plt.ylim(0, 8.5)
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='upper left', fontsize=10)

plt.tight_layout()
plt.savefig('speedup_chart.png')
print("График успешно сохранен в speedup_chart.png")
