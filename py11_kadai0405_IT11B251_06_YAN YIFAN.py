import random

while True:
    win = 0
    lose = 0

    cpu_1 = random.randint(0, 2)
    cpu_2 = random.randint(0, 2)

    user = int(input("手を選択（グー：0、チョキ：1、パー：2、99：終了）："))

    if user == 99:
        print("ゲームを終了します！")
        break

    if user not in [0, 1, 2]:
        print("正しい数字を入力してください。")
        continue

    hands = ["グー", "チョキ", "パー"]

    print(f"あなた：{hands[user]}")
    print(f"CPU1：{hands[cpu_1]}")
    print(f"CPU2：{hands[cpu_2]}")

    # CPU1との勝負
    if user == cpu_1:
        print("CPU1：引き分け")
    elif (user == 0 and cpu_1 == 1) or \
         (user == 1 and cpu_1 == 2) or \
         (user == 2 and cpu_1 == 0):
        print("CPU1：あなたの勝ち！")
        win += 1
    else:
        print("CPU1：あなたの負け！")
        lose += 1

    # CPU2との勝負
    if user == cpu_2:
        print("CPU2：引き分け")
    elif (user == 0 and cpu_2 == 1) or \
         (user == 1 and cpu_2 == 2) or \
         (user == 2 and cpu_2 == 0):
        print("CPU2：あなたの勝ち！")
        win += 1
    else:
        print("CPU2：あなたの負け！")
        lose += 1

    print("--------------------")

    if win == 2:
        print("あなたの勝ち！")
    elif lose == 2:
        print("あなたの負け！")
    else:
        print("引き分け")

    print("--------------------")
