import json

def load_tasks(filename):
    """JSON dosyasından görevleri okur."""
    with open(filename, 'r') as f:
        return json.load(f)

def greedy_schedule(tasks, max_battery):
    # 1. Adım: Görevleri öncelik puanına göre büyükten küçüğe sırala (Açgözlü Yaklaşım)
    sorted_tasks = sorted(tasks, key=lambda x: x['priority'], reverse=True)
    
    scheduled_tasks = []
    total_priority = 0
    remaining_battery = max_battery
    
    for task in sorted_tasks:
        # 2. Adım: Batarya Kontrolü
        if task['energy_cost'] > remaining_battery:
            continue
            
        # 3. Adım: Zaman Çakışması (Overlap) Kontrolü
        overlap = False
        for s_task in scheduled_tasks:
            # İki zaman aralığının kesişme formülü: (BaslangicA < BitisB) VE (BaslangicB < BitisA)
            if task['start_time'] < s_task['end_time'] and s_task['start_time'] < task['end_time']:
                overlap = True
                break
        
        # 4. Adım: Çakışma yoksa ve batarya yetiyorsa görevi programa ekle
        if not overlap:
            scheduled_tasks.append(task)
            total_priority += task['priority']
            remaining_battery -= task['energy_cost']
            
    return scheduled_tasks, total_priority, remaining_battery

if __name__ == "__main__":
    # Ürettiğimiz 50 görevlik veri setini yüklüyoruz
    tasks = load_tasks("tasks_50.json")
    
    # Uydunun toplam batarya kapasitesini belirliyoruz
    max_battery = 200.0 
    
    scheduled, score, battery_left = greedy_schedule(tasks, max_battery)
    
    print("--- AÇGÖZLÜ (GREEDY) ALGORİTMA SONUÇLARI ---")
    print(f"Toplam Görev Sayısı (Talep): {len(tasks)}")
    print(f"Programa Alınan Görev Sayısı: {len(scheduled)}")
    print(f"Toplam Kazanılan Öncelik Skoru: {score}")
    print(f"Kalan Batarya: {round(battery_left, 2)} / {max_battery}")