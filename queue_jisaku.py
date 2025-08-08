MAX = 6
que = [0] * MAX
head = 0
tail = 0

def enqueue(d):
    global tail
    nt = (tail + 1) % MAX
    if nt == head:
        print("空きがありません")
        return
    que[tail] = d
    tail = nt
    print("追加したデータ",d)

def dequeue():
    global head
    if head == tail:
        print("データが存在しません")
        return None
    d = que[head]
    head = (head +1) % MAX
    return d

for i in range(MAX):
    enqueue(i + 1)
for i in range(MAX):
    d = dequeue()
    print("取り出したデータ",d)
    
    
