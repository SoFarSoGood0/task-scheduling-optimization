import json
import random
import math

def load_tasks(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def evaluate_schedule(task_order, max_battery):
    """Verilen görev sırasına göre kısıtları uygulayıp elde edilen skoru hesaplar."""
    scheduled_tasks = []
    total_priority = 0
    remaining_battery = max_battery
    
    for task in task_order:
        if task['energy_cost'] > remaining_battery:
            continue
            
        overlap = False
        for s_task in scheduled_tasks:
            # Çakışma kontrolü
            if task['start_time'] < s_task['end_time'] and s_task['start_time'] < task['end_time']:
                overlap = True
                break
        
        if not overlap:
            scheduled_tasks.append(task)
            total_priority += task['priority']
            remaining_battery -= task['energy_cost']
            
    return scheduled_tasks, total_priority

def simulated_annealing(tasks, max_battery, initial_temp=1000, cooling_rate=0.99, max_iterations=2000):
    # Başlangıç durumu: Görevleri rastgele sırala
    current_order = tasks.copy()
    random.shuffle(current_order)
    
    _, current_score = evaluate_schedule(current_order, max_battery)
    
    best_order = current_order.copy()
    best_score = current_score
    
    temp = initial_temp
    
    for i in range(max_iterations):
        # 1. Komşu Durum Üret: Listedeki rastgele iki görevin yerini değiştir (Swap)
        neighbor_order = current_order.copy()
        idx1, idx2 = random.sample(range(len(neighbor_order)), 2)
        neighbor_order[idx1], neighbor_order[idx2] = neighbor_order[idx2], neighbor_order[idx1]
        
        _, neighbor_score = evaluate_schedule(neighbor_order, max_battery)
        
        # 2. Skor (Enerji) Farkını Hesapla
        delta = neighbor_score - current_score
        
        # 3. Kabul Kriterleri
        if delta > 0:
            # Yeni durum daha iyi, kesinlikle kabul et
            current_order = neighbor_order
            current_score = neighbor_score
            # Gelmiş geçmiş en iyi sonucu güncelle
            if current_score > best_score:
                best_score = current_score
                best_order = current_order.copy()
        else:
            # Yeni durum daha kötü ama yerel tuzaklardan kaçmak için bir şans ver
            # delta negatif olduğu için math.exp(delta / temp) 0 ile 1 arası bir olasılık üretir
            probability = math.exp(delta / temp)
            if random.random() < probability:
                current_order = neighbor_order
                current_score = neighbor_score
                
        # 4. Sıcaklığı Düşür (Soğuma)
        temp *= cooling_rate
        
    best_schedule, _ = evaluate_schedule(best_order, max_battery)
    return best_schedule, best_score

if __name__ == "__main__":
    tasks = load_tasks("tasks_50.json")
    max_battery = 200.0
    
    # max_iterations değerini artırmak sonucu iyileştirebilir ama süreyi uzatır
    best_schedule, best_score = simulated_annealing(tasks, max_battery, max_iterations=5000)
    
    print("--- BENZETİLMİŞ TAVLAMA (SIMULATED ANNEALING) SONUÇLARI ---")
    print(f"Toplam Görev Sayısı (Talep): {len(tasks)}")
    print(f"Programa Alınan Görev Sayısı: {len(best_schedule)}")
    print(f"En İyi Öncelik Skoru: {best_score}")