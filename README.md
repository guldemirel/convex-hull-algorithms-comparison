Markdown

# Convex Hull Algoritmaları Karşılaştırması

Bu proje, bir nokta kümesinin **Konveks Gövdesini (Convex Hull)** bulmak için kullanılan farklı algoritmaların performanslarını ve çalışma mantıklarını analiz eder.

## 🚀 İçerik

Projeye dahil edilen ana bileşenler şunlardır:

- **Brute Force Algoritması ($O(n^3)$):** Her nokta çiftini kontrol ederek tüm noktaların bir tarafta kalıp kalmadığını test eden temel yaklaşım.
- **Graham Scan Algoritması ($O(n \log n)$):** Noktaları açısal olarak sıralayan ve bir yığın (stack) kullanarak hızlıca gövdeyi oluşturan verimli yaklaşım.
- **Performans Testi:** Farklı veri büyüklüklerinde (10, 100, 1000+ nokta) algoritmaların çalışma sürelerini ölçen betik.
- **Görselleştirme:** Algoritmaların çıktılarını `matplotlib` kullanarak görselleştiren araç.

## 📊 Performans Analizi

Yapılan testlerde, veri kümesi büyüdükçe algoritmalar arasındaki fark şu şekilde gözlemlenmiştir:

| Algoritma | Karmaşıklık | 100 Nokta | 1000 Nokta |
| :--- | :--- | :--- | :--- |
| **Brute Force** | $O(n^3)$ | Yavaş | Çok Yavaş (Verimsiz) |
| **Graham Scan** | $O(n \log n)$ | Çok Hızlı | Anlık |

## 🛠️ Kurulum ve Çalıştırma

1. Bu depoyu klonlayın:
   ```bash
   git clone [https://github.com/guldemirel/convex-hull-algorithms-comparison.git](https://github.com/guldemirel/convex-hull-algorithms-comparison.git)
Gerekli kütüphaneleri yükleyin:

Bash

pip install matplotlib numpy
Performans testini çalıştırın:

Bash

python performance_test.py
🖼️ Görselleştirme
![Algoritma Görselleştirmesi](ekran_goruntusu.png)
Algoritma çalıştıktan sonra, noktaların etrafında oluşan "en küçük dışbükey küme" kırmızı bir hat ile çizilir. Bu, geometrik olarak tüm noktaları kapsayan en gergin lastik bant modeline benzer.

Bu proje eğitim amaçlı geliştirilmiştir.