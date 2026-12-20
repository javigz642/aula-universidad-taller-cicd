import random

VALOR = 2


def get_dice_roll() -> int:
    return random.randint(1 + VALOR, 6 + VALOR)  # noqa: S311
