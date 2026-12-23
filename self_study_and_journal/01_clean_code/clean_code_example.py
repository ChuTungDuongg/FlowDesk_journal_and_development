def is_within_sla(elapsed_seconds: int, limit_seconds: int) -> bool:
    if elapsed_seconds < 0 or limit_seconds < 0:
        raise ValueError("duration and limit must be non-negative")
    return elapsed_seconds <= limit_seconds


if __name__ == "__main__":
    assert is_within_sla(14400, 14400)
    assert not is_within_sla(14401, 14400)
    print("Kiểm tra SLA thành công")
