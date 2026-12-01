"""Nghiên cứu mở rộng: dùng thời gian chạy thực tế đưa vào classify."""

import sys
import time
import timeit
from do_tang import classify, growth_ratios


def linear_sum(n):
    """Hàm O(n) tự viết."""
    total = 0
    for i in range(n):
        total += i
    return total


def quadratic_pairs(n):
    """Hàm O(n^2) tự viết."""
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            count += 1
    return count


def measure_with_timeit(func, sizes):
    measurements = []
    for n in sizes:
        # Chạy lặp 5 lần, lấy thời gian nhỏ nhất (micro giây) để giảm nhiễu nền
        best_sec = min(timeit.repeat(lambda: func(n), number=1, repeat=5))
        measurements.append((n, round(best_sec * 1_000_000, 2)))
    return measurements


def measure_once_perf_counter(func, sizes):
    measurements = []
    for n in sizes:
        t0 = time.perf_counter()
        func(n)
        t1 = time.perf_counter()
        measurements.append((n, round((t1 - t0) * 1_000_000, 2)))
    return measurements


if __name__ == "__main__":
    sizes = [1000, 2000, 4000, 8000]
    print("Python:", sys.version.split()[0])

    for label, fn in [("O(n) linear_sum", linear_sum), ("O(n^2) quadratic_pairs", quadratic_pairs)]:
        m_min = measure_with_timeit(fn, sizes)
        m_once = measure_once_perf_counter(fn, sizes)
        print(f"--- {label} ---")
        print("  timeit (min 5 lan, us):", m_min, "-> ratios:", growth_ratios(m_min), "-> classify:", classify(m_min))
        print("  perf_counter (1 lan, us):", m_once, "-> ratios:", growth_ratios(m_once), "-> classify:", classify(m_once))
