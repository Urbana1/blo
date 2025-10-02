import random

def janken():
    hands = ["グー", "チョキ", "パー"]
    print("じゃんけんゲームを始めます！")
    print("0: グー, 1: チョキ, 2: パー")

    try:
        user = int(input("あなたの手を選んでください (0-2): "))
        if user not in [0, 1, 2]:
            print("0〜2の数字を選んでください。")
            return

        cpu = random.randint(0, 2)

        print(f"\nあなた: {hands[user]}")
        print(f"コンピュータ: {hands[cpu]}")

        if user == cpu:
            print("あいこです！")
        elif (user == 0 and cpu == 1) or (user == 1 and cpu == 2) or (user == 2 and cpu == 0):
            print("あなたの勝ち！🎉")
        else:
            print("あなたの負け💦")

    except ValueError:
        print("数字を入力してください！")

if __name__ == "__main__":
    janken()
