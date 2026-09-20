import time

append_list = list(range(100000))
insert_list = list(range(100000))

start = time.perf_counter()

for number in range(1000):
    append_list.append(number)

append_time = time.perf_counter() - start

start = time.perf_counter()


for number in range(1_000):
    insert_list.insert(0, number)

insert_time = time.perf_counter() - start

print(f"Append time: {append_time:.6f} seconds")
print(f"Front insertion time: {insert_time:.6f} seconds")