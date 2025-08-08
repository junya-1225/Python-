MAX = 7
stack = [0] * MAX
sp = 0


def push(d): #データを追加する関数
    global sp
    if sp == MAX:
        print("空き領域がありません")
        return
    stack[sp] = d
    sp = sp + 1
    print("追加したデータ",d)

def pop():#データを取り出す関数
    global sp
    if sp == 0:
        print("データが存在しません")
        return None
    sp = sp - 1
    return stack[sp]

for i in range(8):
    push(i * 10)

for i in range(8):
    d = pop()
    print("取り出したデータ",d)
