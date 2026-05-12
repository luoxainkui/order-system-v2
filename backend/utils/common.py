"""
公共工具函数 — 雪花ID / 日期 / HTTP 工具
"""
import os
import time
import random

# ============================================================
# 雪花 ID 生成器（简易版）
# ============================================================
_worker_id = int(os.getenv("WORKER_ID", "1"))
_sequence = 0
_last_timestamp = -1

# 基准时间 2024-01-01 00:00:00
EPOCH = 1704067200000
WORKER_ID_BITS = 5
SEQUENCE_BITS = 12
MAX_WORKER_ID = (1 << WORKER_ID_BITS) - 1
MAX_SEQUENCE = (1 << SEQUENCE_BITS) - 1


def generate_snowflake_id() -> int:
    """生成雪花 ID"""
    global _sequence, _last_timestamp

    timestamp = int(time.time() * 1000)
    if timestamp < _last_timestamp:
        raise Exception("时钟回拨")

    if timestamp == _last_timestamp:
        _sequence = (_sequence + 1) & MAX_SEQUENCE
        if _sequence == 0:
            while timestamp <= _last_timestamp:
                timestamp = int(time.time() * 1000)
    else:
        _sequence = 0

    _last_timestamp = timestamp

    return (
        ((timestamp - EPOCH) << (WORKER_ID_BITS + SEQUENCE_BITS))
        | (_worker_id << SEQUENCE_BITS)
        | _sequence
    )


# ============================================================
# 订单号生成
# ============================================================
def generate_order_no() -> str:
    """生成订单号 ORD + 时间戳 + 4 位随机数"""
    ts = int(time.time())
    rand = random.randint(1000, 9999)
    return f"ORD{ts}{rand}"