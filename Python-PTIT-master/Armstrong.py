
# a) Hàm kiểm tra một số có phải Armstrong 
def is_armstrong(n):
    digits = str(n)
    num_digits = len(digits)
    total = sum(int(d) ** num_digits for d in digits)
    return total == n


# b) Hàm trả về danh sách n số Armstrong đầu tiên
def list_n_armstrong(n):
    result = []
    candidate = 0
    while len(result) < n:
        if is_armstrong(candidate):
            result.append(candidate)
        candidate += 1
    return result


# c) Lọc số Armstrong từ danh sách cho trước, sắp xếp tăng dần, không trùng nhau
def get_armstrong(my_list):
    result = list(set(x for x in my_list if is_armstrong(x)))
    result.sort()
    return result


# d) Đọc file văn bản, đếm tần suất xuất hiện của các từ có key là số Armstrong
def get_frequency(path_to_file):
    from collections import defaultdict

    freq = defaultdict(int)

    with open(path_to_file, 'r', encoding='utf-8') as f:
        text = f.read()

    # Tách từng từ (token) trong văn bản
    words = text.split()

    for word in words:
        # Lấy key: chỉ giữ chữ số, kiểm tra xem có phải số Armstrong không
        digits_only = ''.join(c for c in word if c.isdigit())
        if digits_only and is_armstrong(int(digits_only)):
            freq[int(digits_only)] += 1

    # Ghi kết quả vào file log
    with open(r'D:\get_frequency.log', 'w', encoding='utf-8') as log:
        for key, value in sorted(freq.items()):
            log.write(f"{key}: {value}\n")

    return dict(freq)


# e) Hàm main kiểm thử
def main():
    print("=" * 50)
    print("a) Kiểm tra is_armstrong:")
    test_cases = [0, 1, 153, 370, 371, 407, 100, 200]
    for num in test_cases:
        print(f"   is_armstrong({num}) = {is_armstrong(num)}")

    print("\nb) 15 số Armstrong đầu tiên:")
    print("  ", list_n_armstrong(15))

    print("\nc) get_armstrong từ danh sách [153, 100, 370, 200, 371, 153, 1]:")
    my_list = [153, 100, 370, 200, 371, 153, 1]
    print("  ", get_armstrong(my_list))

    print("\nd) get_frequency - đọc file my_text_1.txt:")
    try:
        result = get_frequency("my_text_1.txt")
        print("   Kết quả:", result)
        print("   Đã lưu vào D:\\get_frequency.log")
    except FileNotFoundError:
        print("   (Không tìm thấy file my_text_1.txt - bỏ qua)")


if __name__ == "__main__":
    main()