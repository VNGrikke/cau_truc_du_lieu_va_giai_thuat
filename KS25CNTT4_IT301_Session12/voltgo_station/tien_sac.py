"""Phần 2 (AI-1): tính tiền sạc theo bậc bằng đệ quy và định dạng tiền."""

BANG_GIA = [
    (10, 3500),
    (20, 4000),
    (None, 4500),
]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tính tiền sạc theo bậc bằng đệ quy (không vòng lặp, comprehension, sum, map, reduce).
    Mỗi phần tử của bang_gia có dạng (số kWh của bậc, đơn giá), bậc cuối là (None, đơn giá)."""
    if kwh <= 0 or not bang_gia:
        return 0
    han_muc, don_gia = bang_gia[0]
    if han_muc is None or kwh <= han_muc:
        return kwh * don_gia
    return han_muc * don_gia + tien_sac(kwh - han_muc, bang_gia[1:])


def dinh_dang_tien(so_tien):
    """Định dạng số tiền nguyên với dấu chấm phân cách hàng nghìn (ví dụ 137500 -> '137.500')."""
    return f"{int(so_tien):,}".replace(",", ".")
