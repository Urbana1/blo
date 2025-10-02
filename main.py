import random

def janken():
    hands = ["グー", "チョキ", "パー"]
    print("じゃんけんゲームを始めます！")

    # GitHub Actions用 → ユーザーの手もランダムにする
    user = random.randint(0, 2)
    cpu = random.randint(0, 2)

    print(f"\nあなた: {hands[user]}")
    print(f"コンピュータ: {hands[cpu]}")

    if user == cpu:
        print("あいこです！")
    elif (user == 0 and cpu == 1) or (user == 1 and cpu == 2) or (user == 2 and cpu == 0):
        print("あなたの勝ち！🎉")
    else:
        print("あなたの負け💦")

if __name__ == "__main__":
    janken()
