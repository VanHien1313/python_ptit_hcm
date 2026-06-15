# ============================================================
# CÁC HÀM SỐ HỌC CƠ BẢN
# ============================================================

# ---- 1. N số Fibonacci đầu tiên ----
def list_n_fibonacci(n):
    result = []
    a, b = 0, 1
    while len(result) < n:
        result.append(a)
        a, b = b, a + b
    return result


# ---- 2. N số nguyên tố đầu tiên ----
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

def list_n_prime(n):
    result = []
    candidate = 2
    while len(result) < n:
        if is_prime(candidate):
            result.append(candidate)
        candidate += 1
    return result


# ---- 3. N số Hoàn hảo đầu tiên ----
# Số hoàn hảo: tổng các ước số thực sự = chính nó
# Ví dụ: 6 = 1+2+3, 28 = 1+2+4+7+14
def is_perfect(n):
    if n < 2:
        return False
    total = sum(i for i in range(1, n) if n % i == 0)
    return total == n

def list_n_perfect(n):
    result = []
    candidate = 2
    while len(result) < n:
        if is_perfect(candidate):
            result.append(candidate)
        candidate += 1
    return result


# ---- 4. N số Armstrong đầu tiên ----
def is_armstrong(n):
    digits = str(n)
    k = len(digits)
    return sum(int(d)**k for d in digits) == n

def list_n_armstrong(n):
    result = []
    candidate = 0
    while len(result) < n:
        if is_armstrong(candidate):
            result.append(candidate)
        candidate += 1
    return result


# ---- 5. N số Harshad đầu tiên ----
# Số Harshad: chia hết cho tổng các chữ số của nó
# Ví dụ: 18 / (1+8) = 18/9 = 2
def is_harshad(n):
    if n < 1:
        return False
    digit_sum = sum(int(d) for d in str(n))
    return n % digit_sum == 0

def list_n_harshad(n):
    result = []
    candidate = 1
    while len(result) < n:
        if is_harshad(candidate):
            result.append(candidate)
        candidate += 1
    return result


# ---- 6. Ước số chung lớn nhất (GCD) ----
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# ---- 7. Bội số chung nhỏ nhất (LCM) ----
def lcm(a, b):
    return a * b // gcd(a, b)


# ============================================================
# KIỂM THỬ
# ============================================================
def main():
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

    print("\n6. UCLN(48, 18) =", gcd(48, 18))
    print("   UCLN(100, 75) =", gcd(100, 75))

    print("\n7. BCNN(4, 6) =", lcm(4, 6))
    print("   BCNN(12, 18) =", lcm(12, 18))


if __name__ == "__main__":
    main()