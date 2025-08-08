import random
print("Phthonとジャンケンをしましょう。")
print("endと入力してEnterを押すと終了します。")
while True:
    i = input("ジャンケンっ")
    if i == "end": break
    hand = random.choice(["グー","チョキ","パー"])
    print(hand)
