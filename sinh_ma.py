"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""


LIMIT = 100000


def clean_chars(chars):
    # """List ký tự dùng để sinh mã: bỏ khoảng trắng, đổi sang chữ in hoa, mỗi ký tự một lần, xếp tăng dần."""
    normalized = chars.upper()
    unique_chars = {char for char in normalized if not char.isspace()}
    return sorted(unique_chars)


def count_codes(chars, length):
    """Số mã dài length ký tự lấy từ chars (đã làm sạch), hai ký tự đứng cạnh nhau không trùng nhau."""
    # raise NotImplementedError
    cleaned = clean_chars(chars)
    n = len(cleaned)
    
    def count(L):
        if L < 0:
            return 0
        if L == 0:
            return 1
        if n == 0:
            return 0
        if L == 1:
            return n 
        return count(L - 1) * (n - 1)
    
    return count(length)
    
    


def generate_codes(chars, length):
    """List mọi mã dài length ký tự theo quy tắc của count_codes, xếp tăng dần theo thứ tự từ điển."""
    # raise NotImplementedError
    cleaned = clean_chars(chars)
    
    if length < 0:
        return []
    if length == 0:
        return [""]
    if not cleaned:
        return []
    
    def gen(L):
        if L == 1:
            return cleaned[:]
        
        prev_codes = gen(L - 1)
        result = []
        
        for code in prev_codes:
            for ch in cleaned:
                if ch != code[-1]:
                    result.append(code + ch)
        return result
    return gen(length)


def codes_message(chars, length):
    """Thông báo cho bộ phận khuyến mãi."""
    cleaned = clean_chars(chars)

    if length <= 0 or not cleaned:
        return "Cấu hình mã không hợp lệ."

    total = count_codes(chars, length)

    if total == 0:
        return "Không sinh được mã nào với cấu hình này."

    if total > LIMIT:
        return f"Có {total} mã, vượt giới hạn {LIMIT} mã mỗi lần sinh."

    codes = generate_codes(chars, length)
    examples = ", ".join(codes[:3])

    return f"Đã sinh {total} mã, ví dụ: {examples}"


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))
