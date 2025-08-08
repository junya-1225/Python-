import queue

MAX = 5
s = queue.LifoQueue()

print("データを入れる")
for i in range(MAX):
    d = 10 * i
    s.put(d)
    print(d)

print("データを取り出す")
for i in range(MAX):
    d = s.get()
    print(d)
