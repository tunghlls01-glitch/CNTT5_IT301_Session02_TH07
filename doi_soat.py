"""Nghiệp vụ đối soát giao dịch cuối ngày giữa hệ thống cổng thanh toán VNPAY và sao kê ngân hàng.

Mỗi giao dịch là một list: [mã giao dịch, số tiền (đồng)]. Trong mỗi sổ, mã không trùng nhau;
thứ tự trong sổ là thứ tự ghi nhận, không xếp theo mã.
"""
import timeit

SAMPLE_SYSTEM = [["VP1001", 150000], ["VP1002", 2300000], ["VP1003", 89000], ["VP1005", 560000], ["VP1006", 1200000]]
SAMPLE_BANK = [["VP1006", 1200000], ["VP1001", 150000], ["VP1003", 98000], ["VP1004", 45000], ["VP1002", 2300000]]


def make_books():
    """Có sẵn. Trả về (bản sao sổ hệ thống, bản sao sao kê ngân hàng)."""
    return [tx[:] for tx in SAMPLE_SYSTEM], [tx[:] for tx in SAMPLE_BANK]


def make_big_books(n):
    """Có sẵn. Hai sổ giả lập khoảng n giao dịch, có vài giao dịch thiếu và lệch tiền, thứ tự xáo trộn."""
    system = [[f"VP{(k * 7919) % (n + 17):07d}", 10000 + k] for k in range(n)]
    bank = [[code, amount + (1 if k % 97 == 0 else 0)] for k, (code, amount) in enumerate(system) if k % 50]
    bank.reverse()
    return system, bank


def money(amount):
    """Có sẵn. 2300000 -> "2.300.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_tx(book, code_text, amount_text):
    """Thêm giao dịch vào cuối sổ, trả về giao dịch. Lỗi (sổ giữ nguyên):
    "Mã giao dịch phải gồm VP và 4 chữ số trở lên", "Mã <MÃ> đã có trong sổ", "Số tiền phải là số nguyên dương"."""
    code = code_text.strip().upper()
    digits = code[2:]
    if (
        not code.startswith("VP")
        or len(digits) < 4
        or not digits.isascii()
        or not digits.isdigit()
    ):
        raise ValueError("Mã giao dịch phải gồm VP và 4 chữ số trở lên")
    for existing_code, _ in book:
        if existing_code == code:
            raise ValueError(f"Mã {code} đã có trong sổ")
    try:
        amount = int(amount_text)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương") from None
    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    transaction = [code, amount]
    book.append(transaction)
    return transaction


def summary(book):
    """(số giao dịch, tổng tiền)."""
    count = len(book)
    total = 0
    for _, amount in book:
        total += amount
    return count, total



def reconcile_v1(system, bank):
    """Giải pháp 1. Trả về bộ (mã chỉ có ở hệ thống, mã chỉ có ở ngân hàng, list bộ (mã, tiền hệ thống, tiền ngân hàng)
    của các giao dịch lệch tiền); ba list đều xếp tăng dần theo mã; không làm đổi system, bank."""
    only_system = []
    only_bank = []
    mismatched = []

    for system_code, system_amount in system:
        for bank_code, bank_amount in bank:
            if system_code == bank_code:
                if system_amount != bank_amount:
                    mismatched.append((system_code, system_amount, bank_amount))
                break
        else:
            only_system.append(system_code)

    for bank_code, _ in bank:
        for system_code, _ in system:
            if bank_code == system_code:
                break
        else:
            only_bank.append(bank_code)
    only_system.sort()
    only_bank.sort()
    mismatched.sort(key=lambda entry: entry[0])

    return only_system, only_bank, mismatched


def reconcile_v2(system, bank):
    """Giải pháp 2: cùng đầu ra với reconcile_v1, cách làm khác và nhanh hơn rõ rệt khi sổ lớn."""
    sorted_system = sorted(system, key=lambda tx: tx[0])
    sorted_bank = sorted(bank, key=lambda tx: tx[0])

    only_system = []
    only_bank = []
    mismatched = []

    i = 0
    j = 0

    while i < len(sorted_system) and j < len(sorted_bank):
        system_code, system_amount = sorted_system[i]
        bank_code, bank_amount = sorted_bank[j]

        if system_code < bank_code:
            only_system.append(system_code)
            i += 1
        elif bank_code < system_code:
            only_bank.append(bank_code)
            j += 1
        else:
            if system_amount != bank_amount:
                mismatched.append((system_code, system_amount, bank_amount))
            i += 1
            j += 1

    for code, _ in sorted_system[i:]:
        only_system.append(code)
    for code, _ in sorted_bank[j:]:
        only_bank.append(code)

    return only_system, only_bank, mismatched


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_books(n): đo bằng timeit thời gian một lần reconcile_v1 và reconcile_v2 (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    results = []
    for n in sizes:
        system, bank = make_big_books(n)
        seconds_v1 = timeit.timeit(lambda: reconcile_v1(system, bank), number=number)
        seconds_v2 = timeit.timeit(lambda: reconcile_v2(system, bank), number=number)
        ms_v1 = seconds_v1 * 1000 / number
        ms_v2 = seconds_v2 * 1000 / number
        results.append((n, ms_v1, ms_v2))
    return results
