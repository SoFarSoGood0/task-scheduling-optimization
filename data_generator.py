import json
import random

def generate_satellite_tasks(num_tasks, output_filename="tasks.json"):
    tasks = []
    
    # Simülasyon ufku: Uydunun aktif olacağı toplam süre (örn: 1000 zaman birimi)
    max_time = 1000 
    
    for i in range(1, num_tasks + 1):
        # Görevin süresi 5 ile 20 birim arası sürebilir
        duration = random.randint(5, 20)
        
        # Başlangıç zamanı
        start_time = random.randint(0, max_time - duration)
        end_time = start_time + duration
        
        # Görev önceliği (1 en düşük, 10 en yüksek)
        priority = random.randint(1, 10)
        
        # Görevin enerji maliyeti (Süreyle orantılı ama ufak sapmalar var)
        energy_cost = duration * random.uniform(0.5, 1.5)
        
        task = {
            "task_id": i,
            "start_time": start_time,
            "end_time": end_time,
            "duration": duration,
            "priority": priority,
            "energy_cost": round(energy_cost, 2)
        }
        tasks.append(task)
        
    # JSON dosyasına yazma
    with open(output_filename, 'w') as f:
        json.dump(tasks, f, indent=4)
        
    print(f"{num_tasks} adet görev başarıyla '{output_filename}' dosyasına kaydedildi.")

# Test için 50 görevlik küçük bir set oluşturalım
if __name__ == "__main__":
    generate_satellite_tasks(50, "tasks_50.json")