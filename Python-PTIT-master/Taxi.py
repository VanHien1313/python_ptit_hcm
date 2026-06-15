import math

def taxi_bill(km):
    tien = 0

    if km <= 0:
        return 0

    # Đoạn 1: 0 -> 0.3 km
    if km >= 0.3:
        tien += 0.3 * 20000
    else:
        tien += km * 20000
        return round(tien * 1.05)

    # Đoạn 2: 0.3 -> 3 km
    if km >= 3:
        tien += (3 - 0.3) * 18600
    else:
        tien += (km - 0.3) * 18600
        return round(tien * 1.05)

    # Đoạn 3: 3 -> 11 km
    if km >= 11:
        tien += (11 - 3) * 14200
    else:
        tien += (km - 3) * 14200
        return round(tien * 1.05)

    # Đoạn 4: 11 -> 20 km
    if km >= 20:
        tien += (20 - 11) * 13000
    else:
        tien += (km - 11) * 13000
        return round(tien * 1.05)

    # Đoạn 5: 20 -> 30 km
    if km >= 30:
        tien += (30 - 20) * 12000
    else:
        tien += (km - 20) * 12000
        return round(tien * 1.05)

    # Đoạn 6: > 30 km
    tien += (km - 30) * 11000

    # Giảm 10% nếu đi trên 120 km
    if km > 120:
        tien *= 0.9

    # Thuế VAT 5%
    tien *= 1.05

    return round(tien)


km = float(input("Nhập số km: "))
so_tien = taxi_bill(km)
print(f"Số tiền taxi phải trả: {so_tien:,} VND")