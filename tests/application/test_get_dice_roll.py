from app.application.get_dice_roll import get_dice_roll

VALOR = 2


def test_result_is_a_valid_dice_value() -> None:
    for _ in range(100):
        result = get_dice_roll()
        assert isinstance(result, int)
        assert result in {1 + VALOR, 2 + VALOR, 3 + VALOR, 4 + VALOR, 5 + VALOR, 6 + VALOR}
