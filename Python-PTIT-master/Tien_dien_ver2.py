
BANG_GIA = [
    (50,   1728),
    (100,  1786),
    (200,  2074),
    (300,  2612),
    (400,  2919),
    (None, 3015),
]


def tinh_tien_dien(kwh):
    """
    Tinh tien dien theo bieu gia 6 bac.
    - kwh: so kWh su dung trong thang
    - Tra ve tong tien chua thue
    """
    tong = 0
    moc_truoc = 0  # moc duoi cua bac hien tai

    for gioi_han, don_gia in BANG_GIA:
        if gioi_han is None:
            # Bac cuoi: tinh het phan con lai
            tong += (kwh - moc_truoc) * don_gia
            break

        if kwh <= gioi_han:
            # Kwh nam trong bac nay
            tong += (kwh - moc_truoc) * don_gia
            break
        else:
            # Tinh het bac nay roi sang bac tiep theo
            tong += (gioi_han - moc_truoc) * don_gia
            moc_truoc = gioi_han

    return tong


def tinh_tien_co_thue(kwh, thue_vat=0.08):
    """
    Tinh tien dien co thue VAT (mac dinh 8%).
    """
    tien_goc = tinh_tien_dien(kwh)
    thue = tien_goc * thue_vat
    tong = tien_goc + thue
    return tien_goc, thue, round(tong)


def xac_dinh_bac(kwh):
    """
    Xac dinh so bac dien da su dung.
    """
    moc_truoc = 0
    for bac, (gioi_han, _) in enumerate(BANG_GIA, start=1):
        if gioi_han is None or kwh <= gioi_han:
            return bac
        moc_truoc = gioi_han
    return len(BANG_GIA)


def in_hoa_don(ten_kh, ma_kh, kwh):
    """
    In hoa don tien dien cho khach hang.
    """
    tien_goc, thue, tong = tinh_tien_co_thue(kwh)
    bac = xac_dinh_bac(kwh)

    print("=" * 45)
    print("         HOA DON TIEN DIEN")
    print("=" * 45)
    print(f"  Khach hang : {ten_kh}")
    print(f"  Ma KH      : {ma_kh}")
    print(f"  So dien    : {kwh} kWh")
    print(f"  Bac dien   : Bac {bac}")
    print("-" * 45)

    # Chi tiet tung bac
    moc_truoc = 0
    for i, (gioi_han, don_gia) in enumerate(BANG_GIA, start=1):
        if gioi_han is None:
            so_kwh = kwh - moc_truoc
            thanh_tien = so_kwh * don_gia
            print(f"  Bac {i} (> 400 kWh): {so_kwh} x {don_gia:,} = {thanh_tien:,} dong")
            break
        if kwh > moc_truoc:
            so_kwh = min(kwh, gioi_han) - moc_truoc
            thanh_tien = so_kwh * don_gia
            print(f"  Bac {i} ({moc_truoc+1:>3}-{gioi_han} kWh): {so_kwh:>3} x {don_gia:,} = {thanh_tien:,} dong")
        if kwh <= gioi_han:
            break
        moc_truoc = gioi_han

    print("-" * 45)
    print(f"  Tien goc   : {tien_goc:>12,} dong")
    print(f"  Thue VAT 8%: {thue:>12,.0f} dong")
    print(f"  TONG CONG  : {tong:>12,} dong")
    print("=" * 45)


# ============================================================
# MAIN KIEM THU
# ============================================================
def main():
    print("--- Kiem tra tinh_tien_dien ---")
    test = [50, 100, 150, 200, 300, 400, 500]
    for kwh in test:
        print(f"  {kwh} kWh -> {tinh_tien_dien(kwh):,} dong")

    print()
    in_hoa_don("Nguyen Van A", "KH001", 150)
    print()
    in_hoa_don("Tran Thi B",   "KH002", 450)


if __name__ == "__main__":
    main()