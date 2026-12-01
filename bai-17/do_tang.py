"""Phân loại độ phức tạp của báo cáo từ các lần đo số bước, cho nhóm hiệu năng của Shopee."""


def check_measurements(measurements):
    """Trả về bản sao các lần đo đã xếp theo n tăng dần; báo ValueError nếu số đo không hợp lệ (xem đề, mục 2.1)."""
    if len(measurements) < 3:
        raise ValueError("Cần ít nhất 3 lần đo.")

    # Tạo bản sao đã sắp xếp theo n tăng dần (không sửa list measurements gốc) -> O(m log m)
    ordered = sorted(measurements, key=lambda item: item[0])

    for _, steps in ordered:
        if steps <= 0:
            raise ValueError("Số bước phải lớn hơn 0.")

    if ordered[0][0] <= 0:
        raise ValueError("Các lần đo phải có n tăng gấp đôi.")
    for i in range(1, len(ordered)):
        if ordered[i][0] != ordered[i - 1][0] * 2:
            raise ValueError("Các lần đo phải có n tăng gấp đôi.")

    return ordered


def growth_ratios(measurements):
    """Trả về list tỉ lệ số bước giữa hai lần đo liên tiếp, làm tròn 2 chữ số (xem đề, mục 2.2)."""
    ordered = check_measurements(measurements)
    # Duyệt qua m - 1 cặp liên tiếp -> O(m)
    return [round(ordered[i][1] / ordered[i - 1][1], 2) for i in range(1, len(ordered))]


def classify(measurements):
    """Trả về lớp độ phức tạp theo bảng quy tắc ở mục 2.3 của đề."""
    ordered = check_measurements(measurements)
    ratios = growth_ratios(ordered)

    first_steps = ordered[0][1]
    if all(steps == first_steps for _, steps in ordered):
        return "O(1)"
    if any(r < 1 for r in ratios):
        return "Không xác định"

    avg_ratio = sum(ratios) / len(ratios)
    if avg_ratio < 1.5:
        return "O(log n)"
    if avg_ratio < 2.15:
        return "O(n)"
    if avg_ratio < 3:
        return "O(n log n)"
    if avg_ratio < 5:
        return "O(n^2)"
    return "Không xác định"


def report_line(name, measurements):
    """Trả về một dòng của bảng hiệu năng (xem đề, mục 2.4)."""
    try:
        ratios = growth_ratios(measurements)
        label = classify(measurements)
        avg_ratio = sum(ratios) / len(ratios)
        return f"{name}: {label} (tỉ lệ trung bình {avg_ratio:.2f})"
    except ValueError as err:
        return f"{name}: số đo không hợp lệ - {err}"


if __name__ == "__main__":
    reports = {
        "in_tieu_de": [(1000, 4), (2000, 4), (4000, 4), (8000, 4)],
        "tim_don": [(1000, 10), (2000, 11), (4000, 12), (8000, 13)],
        "tong_doanh_thu": [(1000, 1002), (2000, 2002), (4000, 4002), (8000, 8002)],
        "xep_hang": [(1000, 9976), (2000, 21952), (4000, 47904), (8000, 103808)],
        "don_trung": [(4000, 7998000), (1000, 499500), (2000, 1999000)],
        "do_nham": [(1000, 500), (3000, 1500), (9000, 4500)],
        "thieu_so_do": [(1000, 10), (2000, 20)],
        "giam_dan": [(1000, 90), (2000, 60), (4000, 30)],
    }
    for name, data in reports.items():
        print(report_line(name, data))
    print("Tỉ lệ của don_trung:", growth_ratios(reports["don_trung"]))
    print("Số đo don_trung giữ nguyên thứ tự:", reports["don_trung"][0])
