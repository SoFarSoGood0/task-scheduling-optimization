# Task Scheduling Optimization

Uydu görev zamanlama problemini üç farklı yaklaşımla çözen ve sonuçlarını karşılaştıran bir çalışma:
**Açgözlü (Greedy)**, **Benzetilmiş Tavlama (Simulated Annealing)** ve **Genetik Algoritma (GA)**.

## Problem

Bir uydunun gerçekleştirebileceği bir görev listesi vardır. Her görevin bir başlangıç/bitiş zamanı,
öncelik puanı ve enerji (batarya) maliyeti bulunur. Amaç, aşağıdaki kısıtlar altında
**programa alınan görevlerin toplam öncelik skorunu en yükseğe çıkarmaktır**:

- **Batarya kısıtı:** Seçilen görevlerin toplam enerji maliyeti, uydunun batarya kapasitesini aşamaz.
- **Zaman çakışması kısıtı:** Zaman aralıkları kesişen iki görev aynı anda programa alınamaz.

## Algoritmalar

| Dosya | Yöntem | Açıklama |
|-------|--------|----------|
| [greedy_scheduler.py](greedy_scheduler.py) | Greedy | Görevleri önceliğe göre büyükten küçüğe sıralar; kısıtlar elverdikçe sırayla ekler. Hızlı ama yerel optimuma takılabilir. |
| [sa_scheduler.py](sa_scheduler.py) | Simulated Annealing | Rastgele bir sıralamadan başlar; komşu çözümleri (swap) sıcaklığa bağlı olasılıkla kabul ederek yerel tuzaklardan kaçar. |
| [ga_scheduler.py](ga_scheduler.py) | Genetic Algorithm | Sıralı çaprazlama (OX), swap mutasyonu ve elitizm ile popülasyonu nesiller boyunca evrimleştirir. |

Yardımcı dosyalar:

- [data_generator.py](data_generator.py) — Rastgele sentetik görev veri seti üretir.
- [benchmark.py](benchmark.py) — Üç algoritmayı aynı veri seti üzerinde çalıştırıp skor ve çalışma süresini `matplotlib` ile karşılaştırır.
- [tasks_50.json](tasks_50.json) — 50 görevlik örnek veri seti.

## Kurulum

```bash
pip install matplotlib
```

> Algoritma dosyaları yalnızca standart kütüphaneyi kullanır; `matplotlib` sadece `benchmark.py` için gereklidir.

## Kullanım

Her algoritmayı tek başına çalıştırabilirsin:

```bash
python greedy_scheduler.py
python sa_scheduler.py
python ga_scheduler.py
```

Üçünü karşılaştıran benchmark grafiğini üretmek için:

```bash
python benchmark.py
```

Yeni bir veri seti oluşturmak için:

```bash
python data_generator.py
```

## Veri Formatı

Her görev şu alanlardan oluşur:

```json
{
    "task_id": 1,
    "start_time": 120,
    "end_time": 135,
    "duration": 15,
    "priority": 8,
    "energy_cost": 12.4
}
```

## Parametreler

Varsayılan batarya kapasitesi `max_battery = 200.0`'dır. Algoritma ayarları
(SA için `max_iterations`, `cooling_rate`; GA için `pop_size`, `generations`, `mutation_rate`)
ilgili dosyalardaki fonksiyon parametrelerinden değiştirilebilir.
