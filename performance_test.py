import time
import random
import math

# --- ALGORİTMALAR ---

def get_cross_product(p1, p2, p3):
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])

def brute_force_convex_hull(points):
    n = len(points)
    if n < 3: return points
    hull_nodes = set()
    for i in range(n):
        for j in range(n):
            if i == j: continue
            all_on_one_side = True
            first_side = 0
            for k in range(n):
                if k == i or k == j: continue
                side = get_cross_product(points[i], points[j], points[k])
                current_side = 1 if side > 0 else (-1 if side < 0 else 0)
                if current_side == 0: continue
                if first_side == 0: first_side = current_side
                elif first_side != current_side:
                    all_on_one_side = False
                    break
            if all_on_one_side:
                hull_nodes.add(points[i])
                hull_nodes.add(points[j])
    return list(hull_nodes)

def graham_scan(points):
    n = len(points)
    if n < 3: return points
    start_point = min(points, key=lambda p: (p[1], p[0]))
    sorted_points = sorted(points, key=lambda p: (
        math.atan2(p[1] - start_point[1], p[0] - start_point[0]),
        (p[0] - start_point[0])**2 + (p[1] - start_point[1])**2))
    hull = []
    for p in sorted_points:
        while len(hull) >= 2 and get_cross_product(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)
    return hull

# --- PERFORMANS TESTİ ---

def run_test(point_count):
    # Rastgele noktalar oluştur (0-1000 arası koordinatlar)
    test_points = [(random.randint(0, 1000), random.randint(0, 1000)) for _ in range(point_count)]
    
    print(f"\n--- Test Ölçümü: {point_count} Nokta ---")
    
    # Brute Force Ölçümü (Nokta sayısı çoksa ölçme, çok uzun sürer)
    if point_count <= 300:
        start = time.time()
        brute_force_convex_hull(test_points)
        bf_time = time.time() - start
        print(f"Brute Force Süre  : {bf_time:.6f} saniye")
    else:
        print("Brute Force Süre  : ATLANDI (Çok uzun süreceği için)")
        bf_time = None

    # Graham Scan Ölçümü
    start = time.time()
    graham_scan(test_points)
    gs_time = time.time() - start
    print(f"Graham Scan Süre  : {gs_time:.6f} saniye")
    
    if bf_time:
        print(f"Hız Farkı         : Graham Scan, Brute Force'tan {int(bf_time/gs_time)} kat daha hızlı!")

# Farklı büyüklüklerde testleri çalıştır
test_sizes = [10, 100, 300, 1000, 5000]
for size in test_sizes:
    run_test(size)