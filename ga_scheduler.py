import json
import random

def load_tasks(filename):
    with open(filename, 'r') as f:
        return json.load(f)

def evaluate_schedule(task_order, max_battery):
    """Görev sırasını değerlendirip fitness (uygunluk/başarı) skorunu döndürür."""
    scheduled_tasks = []
    total_priority = 0
    remaining_battery = max_battery
    
    for task in task_order:
        if task['energy_cost'] > remaining_battery:
            continue
            
        overlap = False
        for s_task in scheduled_tasks:
            if task['start_time'] < s_task['end_time'] and s_task['start_time'] < task['end_time']:
                overlap = True
                break
        
        if not overlap:
            scheduled_tasks.append(task)
            total_priority += task['priority']
            remaining_battery -= task['energy_cost']
            
    return scheduled_tasks, total_priority

def create_initial_population(tasks, pop_size):
    population = []
    for _ in range(pop_size):
        individual = tasks.copy()
        random.shuffle(individual)
        population.append(individual)
    return population

def crossover(parent1, parent2):
    """Sıralı Çaprazlama (Order Crossover - OX)"""
    size = len(parent1)
    child = [None] * size
    
    # Ebeveyn 1'den rastgele bir genetik kesit al
    start, end = sorted(random.sample(range(size), 2))
    child[start:end+1] = parent1[start:end+1]
    
    # Kalan boşlukları Ebeveyn 2'deki sıraya göre doldur
    p2_idx = 0
    for i in range(size):
        if child[i] is None:
            # Ebeveyn 2'deki task zaten çocukta varsa atla
            while parent2[p2_idx] in child:
                p2_idx += 1
            child[i] = parent2[p2_idx]
            
    return child

def mutate(individual, mutation_rate):
    """Swap Mutasyonu: Rastgele iki genin (görevin) yerini değiştirir."""
    if random.random() < mutation_rate:
        idx1, idx2 = random.sample(range(len(individual)), 2)
        individual[idx1], individual[idx2] = individual[idx2], individual[idx1]
    return individual

def genetic_algorithm(tasks, max_battery, pop_size=50, generations=100, mutation_rate=0.1):
    population = create_initial_population(tasks, pop_size)
    
    best_schedule = None
    best_score = -1
    
    for generation in range(generations):
        # 1. Popülasyonu Değerlendir (Fitness Hesaplama)
        scored_population = []
        for ind in population:
            schedule, score = evaluate_schedule(ind, max_battery)
            scored_population.append((ind, score, schedule))
            
            if score > best_score:
                best_score = score
                best_schedule = schedule
                
        # 2. Seçilim (Tournament Selection)
        # Skoru yüksek olanların seçilme ihtimalini artırmak için sıralıyoruz
        scored_population.sort(key=lambda x: x[1], reverse=True)
        # Sadece en iyi %50'yi ebeveyn olarak ayır (Elitizm)
        parents = [x[0] for x in scored_population[:pop_size//2]]
        
        # 3. Yeni Jenerasyon Üretimi
        next_generation = []
        # En iyi çözümü kaybetmemek için doğrudan yeni nesle aktar
        next_generation.append(parents[0])
        
        while len(next_generation) < pop_size:
            p1, p2 = random.sample(parents, 2)
            child = crossover(p1, p2)
            child = mutate(child, mutation_rate)
            next_generation.append(child)
            
        population = next_generation
        
    return best_schedule, best_score

if __name__ == "__main__":
    tasks = load_tasks("tasks_50.json")
    max_battery = 200.0
    
    best_schedule, best_score = genetic_algorithm(tasks, max_battery, pop_size=50, generations=150)
    
    print("--- GENETİK ALGORİTMA (GA) SONUÇLARI ---")
    print(f"Toplam Görev Sayısı (Talep): {len(tasks)}")
    print(f"Programa Alınan Görev Sayısı: {len(best_schedule)}")
    print(f"En İyi Öncelik Skoru: {best_score}")