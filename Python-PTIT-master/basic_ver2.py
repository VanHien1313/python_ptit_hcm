# ============================================================
# THƯ VIỆN SỐ HỌC
# ============================================================


# ----------------------------
# KIỂM TRA
# ----------------------------

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def is_perfect(n):
    if n < 2:
        return False
    return sum(i for i in range(1, n) if n % i == 0) == n


def is_harshad(n):
    if n < 1:
        return False
    return n % sum(int(d) for d in str(n)) == 0


def is_armstrong(n):
    digits = str(n)
    k = len(digits)
    return sum(int(d)**k for d in digits) == n


def is_twin_prime(a, b):
    return is_prime(a) and is_prime(b) and abs(a - b) == 2


# ----------------------------
# DANH SÁCH N SỐ ĐẦU TIÊN
# ----------------------------

def list_n_fibonacci(n):
    result = []
    a, b = 0, 1
    while len(result) < n:
        result.append(a)
        a, b = b, a + b
    return result


def list_n_prime(n):
    result = []
    candidate = 2
    while len(result) < n:
        if is_prime(candidate):
            result.append(candidate)
        candidate += 1
    return result


def list_n_perfect(n):
    result = []
    candidate = 2
    while len(result) < n:
        if is_perfect(candidate):
            result.append(candidate)
        candidate += 1
    return result


def list_n_armstrong(n):
    result = []
    candidate = 0
    while len(result) < n:
        if is_armstrong(candidate):
            result.append(candidate)
        candidate += 1
    return result


def list_n_harshad(n):
    result = []
    candidate = 1
    while len(result) < n:
        if is_harshad(candidate):
            result.append(candidate)
        candidate += 1
    return result


# ----------------------------
# UCLN VÀ BCNN
# ----------------------------

def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


# ----------------------------
# MAIN KIEM THU
# ----------------------------

def main():
    # --- Danh sach ---
    print("1. 10 so Fibonacci dau tien:")
    print("  ", list_n_fibonacci(10))

    print("\n2. 10 so nguyen to dau tien:")
    print("  ", list_n_prime(10))

    print("\n3. 4 so Hoan hao dau tien:")
    print("  ", list_n_perfect(4))

    print("\n4. 10 so Armstrong dau tien:")
    print("  ", list_n_armstrong(10))

    print("\n5. 15 so Harshad dau tien:")
    print("  ", list_n_harshad(15))

    print("\n6. UCLN va BCNN:")
    print("   gcd(48, 18) =", gcd(48, 18))
    print("   lcm(4, 6)   =", lcm(4, 6))

    # --- Kiem tra ---
    print("\n--- KIEM TRA ---")

    test_nums = [6, 28, 100, 153, 18, 13]
    for num in test_nums:
        print(f"\n  So {num}:")
        print(f"    is_perfect   = {is_perfect(num)}")
        print(f"    is_prime     = {is_prime(num)}")
        print(f"    is_harshad   = {is_harshad(num)}")
        print(f"    is_armstrong = {is_armstrong(num)}")

    print("\n  Hai so nguyen to cung nhau (twin prime):")
    pairs = [(3, 5), (11, 13), (4, 7), (17, 19)]
    for a, b in pairs:
        print(f"    is_twin_prime({a}, {b}) = {is_twin_prime(a, b)}")


if __name__ == "__main__":
    main()