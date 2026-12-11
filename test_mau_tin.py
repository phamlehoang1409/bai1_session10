from mau_tin import matches, is_balanced


def check(cond):
    if not cond:
        raise AssertionError


def test_cap_dung():
    check(matches("(", ")") and matches("[", "]") and matches("{", "}"))
    check(not matches("(", "]") and not matches("{", ")"))


def test_hop_le():
    check(is_balanced("Chào {ten}, đơn [{ma_don}] đã giao (dự kiến {ngay})."))
    check(is_balanced("Không có ngoặc") and is_balanced(""))


def test_lech_cap():
    check(not is_balanced("Mã {ma_giam] giảm 10%"))
    check(not is_balanced("([)]"))


def test_mo_thua_dong_thua():
    check(not is_balanced("Đơn (dự kiến {ngay}"))
    check(not is_balanced("Hoàn tiền) cho đơn {ma_don}"))
    check(not is_balanced(")("))
