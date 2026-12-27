import random

CHOICES = ("rock", "paper", "scissors")
LABELS = {"rock": "Камень", "paper": "Бумага", "scissors": "Ножницы"}
BEATS = {"rock": "scissors", "scissors": "paper", "paper": "rock"}


def decide_winner(player: str, bot: str) -> str:
    if player == bot:
        return "draw"
    return "player" if BEATS[player] == bot else "bot"


def main() -> None:
    print("Камень, ножницы, бумага (rock / paper / scissors, q — выход)")
    while True:
        raw = input("Ваш ход: ").strip().lower()
        if raw == "q":
            break
        if raw not in CHOICES:
            print("Неверный ввод. Попробуйте rock, paper или scissors.")
            continue

        bot = random.choice(CHOICES)
        result = decide_winner(raw, bot)
        print(f"Вы: {LABELS[raw]} | Бот: {LABELS[bot]}")
        if result == "draw":
            print("Ничья.")
        elif result == "player":
            print("Вы победили!")
        else:
            print("Победил бот.")


if __name__ == "__main__":
    main()