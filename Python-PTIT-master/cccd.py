
def is_valid_cccd(cccd: str) -> bool:
    if len(cccd) != 12 or not cccd.isdigit():
        return False

    total = 0
    for i, digit in enumerate(reversed(cccd)):
        n = int(digit)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n = n // 10 + n % 10
        total += n

    return total % 10 == 0


def get_all_cccd(atm: str) -> list:
    result = []

    if 'X' not in atm.upper():
        if is_valid_cccd(atm):
            return [atm]
        return []

    atm_upper = atm.upper()
    for digit in range(10):
        candidate = atm_upper.replace('X', str(digit))
        if is_valid_cccd(candidate):
            result.append(candidate)

    return result


def main():
    print("a) Kiem tra is_valid_cccd()")

    test_cases = [
        ("079203000009", True),
        ("079203000000", False),
        ("123456789012", None),
    ]

    for cccd, expected in test_cases:
        valid = is_valid_cccd(cccd)
        status = "HOP LE" if valid else "KHONG hop le"
        print(f"  '{cccd}' -> {status}")

    print()
    print("--- Minh hoa tinh TT cho '079203000009' ---")
    cccd_demo = "079203000009"
    total = 0
    for i, d in enumerate(reversed(cccd_demo)):
        n = int(d)
        doubled = (i % 2 == 1)
        orig = n
        if doubled:
            n *= 2
            if n > 9:
                n = n // 10 + n % 10
        total += n
        flag = f"(nhan doi {orig}->{n})" if doubled else ""
        print(f"  vi tri {i+1} tu phai: chu so={orig}  cong={n}  {flag}")
    print(f"  Tong TT = {total}, mod 10 = {total % 10}")
    print(f"  -> {'HOP LE' if total % 10 == 0 else 'KHONG hop le'}")

    print()
    print("b) Kiem tra get_all_cccd() - tim chu so thay X")
    atm_cases = ["07920300000X", "12345678901X"]
    for atm in atm_cases:
        results = get_all_cccd(atm)
        if results:
            print(f"  '{atm}' -> Hop le: {results}")
        else:
            print(f"  '{atm}' -> Khong co so nao hop le")


if __name__ == "__main__":
    main()