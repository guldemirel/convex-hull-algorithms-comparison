def get_side(p1, p2, p3):
    """
    p3 noktasının p1-p2 doğrusunun hangi tarafında olduğunu belirler.
    Pozitif: Sol, Negatif: Sağ, 0: Üzerinde
    """
    return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])

def brute_force_convex_hull(points):
    n = len(points)
    if n < 3:
        return points

    hull_edges = []
    
    # 1. Tüm nokta çiftlerini gez (O(n^2))
    for i in range(n):
        for j in range(n):
            if i == j: continue
            
            p1 = points[i]
            p2 = points[j]
            
            all_on_one_side = True
            first_side = 0
            
            # 2. Geri kalan tüm noktaları kontrol et (O(n))
            for k in range(n):
                if k == i or k == j: continue
                
                side = get_side(p1, p2, points[k])
                
                # Eğer bir nokta tam doğrunun üzerindeyse (side == 0), 
                # bu durumu görmezden gelebiliriz veya dahil edebiliriz.
                # Önemli olan tüm noktaların aynı işaretli tarafta olması.
                if side > 0:
                    current_side = 1
                elif side < 0:
                    current_side = -1
                else:
                    continue
                
                if first_side == 0:
                    first_side = current_side
                elif first_side != current_side:
                    all_on_one_side = False
                    break
            
            # Eğer tüm noktalar aynı taraftaysa, p1-p2 bir kenardır
            if all_on_one_side:
                hull_edges.append((p1, p2))
                
    return hull_edges

# Örnek kullanım:
points = [(0, 3), (1, 1), (2, 2), (4, 4), (0, 0), (1, 2), (3, 1), (3, 3)]
edges = brute_force_convex_hull(points)
print("Konveks Gövde Kenarları:", edges)