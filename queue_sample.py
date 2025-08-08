import queue

MAX = 8
q = queue.Queue()

print("データを入れる")
for i in range(MAX):
    d = 2 ** i
    q.put(d)
    print(d)

print("データを取り出す")
for i in range(MAX):
    d = q.get()
    print(d)
