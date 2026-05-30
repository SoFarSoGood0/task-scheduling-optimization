import time
import json
import matplotlib.pyplot as plt
from greedy_scheduler import greedy_schedule
from sa_scheduler import simulated_annealing
from ga_scheduler import genetic_algorithm

def load_tasks(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def run_benchmark_and_plot(filename, max_battery=200.0):
    tasks = load_tasks(filename)
    print(f"\nVeri Seti: {filename} ({len(tasks)} Görev) Analiz Ediliyor, Lütfen Bekleyin...")
    
    algorithms = ['Greedy', 'Simulated Annealing', 'Genetic Algorithm']
    scores = []
    times = []
    
    # 1. Greedy
    start = time.time()
    _, score_greedy, _ = greedy_schedule(tasks, max_battery)
    t_greedy = time.time() - start
    scores.append(score_greedy)
    times.append(t_greedy)
    
    # 2. Simulated Annealing
    start = time.time()
    _, score_sa = simulated_annealing(tasks, max_battery, max_iterations=2000)
    t_sa = time.time() - start
    scores.append(score_sa)
    times.append(t_sa)
    
    # 3. Genetic Algorithm
    start = time.time()
    _, score_ga = genetic_algorithm(tasks, max_battery, pop_size=50, generations=100)
    t_ga = time.time() - start
    scores.append(score_ga)
    times.append(t_ga)

    # --- MATPLOTLIB İLE GÖRSELLEŞTİRME ---
    
    # Yan yana iki grafik oluşturmak için figür ayarı (1 satır, 2 sütun)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    fig.suptitle(f'Algoritma Performans Karşılaştırması ({len(tasks)} Görev)', fontsize=16, fontweight='bold')

    # Renk paleti
    colors = ['#FF9999', '#66B2FF', '#99FF99']

    # 1. Grafik: Skor Karşılaştırması (Yüksek olan daha iyi)
    bars1 = ax1.bar(algorithms, scores, color=colors, edgecolor='black')
    ax1.set_title('Elde Edilen Toplam Öncelik Skoru\n(Daha yüksek daha iyi)')
    ax1.set_ylabel('Toplam Skor')
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Sütunların üzerine skor değerlerini yazdırma
    for bar in bars1:
        yval = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2, yval + (max(scores)*0.01), int(yval), ha='center', va='bottom', fontweight='bold')

    # 2. Grafik: Süre Karşılaştırması (Düşük olan daha iyi)
    bars2 = ax2.bar(algorithms, times, color=colors, edgecolor='black')
    ax2.set_title('Çalışma Süresi\n(Daha düşük daha iyi)')
    ax2.set_ylabel('Saniye (sn)')
    ax2.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Sütunların üzerine süre değerlerini yazdırma
    for bar in bars2:
        yval = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, yval + (max(times)*0.01), f"{yval:.4f}s", ha='center', va='bottom', fontweight='bold')

    # Grafikleri ekranda göster
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Test edilecek veri seti
    test_files = ["tasks_50.json"] 
    
    for file in test_files:
        run_benchmark_and_plot(file)