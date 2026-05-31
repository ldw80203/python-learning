# 效能量測 — 三個層次的工具
#
# 層次 1：time          → 量某段程式跑多久（最簡單）
# 層次 2:  timeit         → 重複跑取平均，適合微小片段（最準）
# 層次 3:  cProfile       → 拆解整個程式，看哪個函式吃時間（最完整）

# ============================================================
# 層次 1：time.perf_counter()
# ============================================================
# 用「開始時間 → 結束時間」相減算耗時
# perf_counter() 是高精度計時器（單位：秒）

import time

start = time.perf_counter()

# 要測的程式碼
total = 0
for i in range(1_000_000):     # 從 0 加到 999999
    total += i

end = time.perf_counter()
print(f"[time] 耗時 {end - start:.4f} 秒")


# ============================================================
# 層次 2：timeit — 重複跑取平均
# ============================================================
# 為什麼要重複？因為單次跑會受系統干擾（OS 排程、快取）
# timeit 預設跑 1,000,000 次取最佳成績
# 適合「微小片段」的效能比較（哪個寫法更快）

import timeit

# 寫法 A：for 迴圈加總
def method_a():
    total = 0
    for i in range(10000):
        total += i
    return total

# 寫法 B：用內建 sum()
def method_b():
    return sum(range(10000))

# 各跑 1000 次取總時間
time_a = timeit.timeit(method_a, number=1000)
time_b = timeit.timeit(method_b, number=1000)

print(f"[timeit] 寫法 A (for 迴圈): {time_a:.4f} 秒")
print(f"[timeit] 寫法 B (內建 sum): {time_b:.4f} 秒")
print(f"[timeit] B 比 A 快 {time_a / time_b:.1f} 倍")


# ============================================================
# 層次 3：cProfile — 完整剖析
# ============================================================
# 把整個程式拆成每個函式，列出：
#   - 各函式被呼叫幾次
#   - 各函式總耗時
#   - 各函式每次平均耗時
# 適合：「程式跑很慢，但不知道慢在哪」

import cProfile
import pstats

def heavy_work():
    method_a()
    method_b()
    nested()

def nested():
    [x ** 2 for x in range(100000)]

print("\n[cProfile] 完整剖析報告：")
profiler = cProfile.Profile()
profiler.enable()
heavy_work()
profiler.disable()

# 印出前 10 慢的函式
stats = pstats.Stats(profiler).sort_stats('cumulative')
stats.print_stats(10)
