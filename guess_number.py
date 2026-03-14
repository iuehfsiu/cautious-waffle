import random


def main():
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts = 0

    print("=== 猜数字游戏 ===")
    print(f"我已经想好了一个 1-100 之间的整数，你有 {max_attempts} 次机会猜出它！")

    while attempts < max_attempts:
        try:
            guess = int(input(f"\n第 {attempts + 1} 次猜测，请输入数字："))
            if guess < 1 or guess > 100:
                print("请输入 1-100 之间的整数！")
                continue
        except ValueError:
            print("请输入有效的整数！")
            continue

        attempts += 1

        if guess < secret_number:
            print("猜小了！")
        elif guess > secret_number:
            print("猜大了！")
        else:
            print(f"\n恭喜你猜对了！正确答案是 {secret_number}")
            print(f"你只用了 {attempts} 次就猜对了，真棒！")
            break

        if attempts == max_attempts:
            print(f"\n游戏结束！你已经用了 {max_attempts} 次机会。")
            print(f"正确答案是：{secret_number}")


if __name__ == "__main__":
    main()
