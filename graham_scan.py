import math

def get_cross_product(p1, p2, p3):
    """Üç nokta arasındaki yönü belirler: Pozitifse sola dönüş."""
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])

def graham_scan(points):
    n = len(points)
    if n < 3: return points

    # 1. En alt noktayı bul (Y koordinatı en küçük olan)
    start_point = min(points, key=lambda p: (p[1], p[0]))
    
    # 2. Diğer noktaları başlangıç noktasına göre polar açıya göre sırala
    # Açıları aynıysa, daha uzak olan noktayı sona koyarız.
    sorted_points = sorted(points, key=lambda p: (
        math.atan2(p[1] - start_point[1], p[0] - start_point[0]),
        (p[0] - start_point[0])**2 + (p[1] - start_point[1])**2
    ))

    # 3. Yığın (Stack) yapısı ile tarama başlasın
    hull = []
    for p in sorted_points:
        # Eğer yeni nokta sağa dönüş yaptırıyorsa (cross_product <= 0), 
        # yığının sonundaki noktayı çıkar.
        while len(hull) >= 2 and get_cross_product(hull[-2], hull[-1], p) <= 0:
            hull.pop()
        hull.append(p)

    return hull

# Örnek Kullanım:
points = [(0, 3), (1, 1), (2, 2), (4, 4), (0, 0), (1, 2), (3, 1), (3, 3)]
result = graham_scan(points)
print("Konveks Gövde Noktaları:", result)