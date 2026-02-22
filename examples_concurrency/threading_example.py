import threading


def sum_range(start, end):
    total = sum(range(start, end))
    print(f"Sum from {start} to {end-1}: {total}")


threads = []
ranges = [(1, 10001), (10001, 20001), (20001, 30001)]
for r in ranges:
    t = threading.Thread(target=sum_range, args=r)
    threads.append(t)
    t.start()

for t in threads:
    t.join()
print("All threads finished.")
