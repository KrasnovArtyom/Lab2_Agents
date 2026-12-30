# Модульные тесты для игры «Крестики-нолики».
# Используется только встроенный модуль unittest.
# Тесты написаны до основного кода (этап Red в цикле TDD).

import unittest

import tictactoe


class TestCreateBoard(unittest.TestCase):
    """Тесты создания пустого игрового поля."""

    def test_create_empty_board(self):
        """Пустое поле состоит из 9 пустых клеток (пробелов)."""
        board = tictactoe.create_board()
        self.assertEqual(len(board), 9)
        self.assertEqual(board, [" "] * 9)


class TestRenderBoard(unittest.TestCase):
    """Тесты отрисовки игрового поля."""

    def test_render_empty_board(self):
        """Пустое поле отображается с номерами клеток от 1 до 9."""
        board = tictactoe.create_board()
        expected = (
            "1 | 2 | 3\n"
            "---------\n"
            "4 | 5 | 6\n"
            "---------\n"
            "7 | 8 | 9"
        )
        self.assertEqual(tictactoe.render_board(board), expected)

    def test_render_board_with_moves(self):
        """После ходов в поле отображаются символы X и O на своих местах."""
        board = tictactoe.create_board()
        board[0] = "X"  # клетка 1
        board[4] = "O"  # клетка 5
        expected = (
            "X | 2 | 3\n"
            "---------\n"
            "4 | O | 6\n"
            "---------\n"
            "7 | 8 | 9"
        )
        self.assertEqual(tictactoe.render_board(board), expected)


class TestValidateMove(unittest.TestCase):
    """Тесты валидации хода игрока."""

    def setUp(self):
        """Перед каждым тестом создаём пустое поле."""
        self.board = tictactoe.create_board()

    def test_valid_moves_return_indexes(self):
        """Корректные номера клеток 1–9 превращаются в индексы 0–8."""
        self.assertEqual(tictactoe.validate_move(self.board, "1"), 0)
        self.assertEqual(tictactoe.validate_move(self.board, "5"), 4)
        self.assertEqual(tictactoe.validate_move(self.board, "9"), 8)

    def test_letters_are_rejected(self):
        """Ввод букв должен приводить к ошибке ValueError."""
        with self.assertRaises(ValueError):
            tictactoe.validate_move(self.board, "abc")

    def test_empty_string_is_rejected(self):
        """Пустая строка должна приводить к ошибке ValueError."""
        with self.assertRaises(ValueError):
            tictactoe.validate_move(self.board, "")

    def test_spaces_only_is_rejected(self):
        """Строка из одних пробелов должна приводить к ошибке ValueError."""
        with self.assertRaises(ValueError):
            tictactoe.validate_move(self.board, "   ")

    def test_out_of_range_numbers_are_rejected(self):
        """Числа вне диапазона 1–9 должны приводить к ошибке ValueError."""
        for bad_move in ["0", "10", "-1", "100"]:
            with self.subTest(bad_move=bad_move):
                with self.assertRaises(ValueError):
                    tictactoe.validate_move(self.board, bad_move)

    def test_float_is_rejected(self):
        """Дробное число не является номером клетки и должно отклоняться."""
        with self.assertRaises(ValueError):
            tictactoe.validate_move(self.board, "1.5")

    def test_occupied_cell_is_rejected(self):
        """Нельзя сделать ход в уже занятую клетку."""
        self.board[0] = "X"
        with self.assertRaises(ValueError):
            tictactoe.validate_move(self.board, "1")


class TestCheckGameResult(unittest.TestCase):
    """Тесты определения результата игры (победа, ничья или продолжение)."""

    def _board(self, cells):
        """Вспомогательный метод: собирает поле из строки вида 'XO...'."""
        return list(cells)

    def test_game_continues_on_empty_board(self):
        """На пустом поле игра продолжается (None)."""
        board = tictactoe.create_board()
        self.assertIsNone(tictactoe.check_game_result(board))

    def test_game_continues_on_incomplete_board(self):
        """На неполном поле без победителя игра продолжается (None)."""
        board = self._board("XOXXOOOX ")
        self.assertIsNone(tictactoe.check_game_result(board))

    def test_win_by_horizontal(self):
        """Победа по горизонтали (верхняя строка)."""
        board = self._board("XXXOO    ")
        self.assertEqual(tictactoe.check_game_result(board), "X")

    def test_win_by_vertical(self):
        """Победа по вертикали (первый столбец)."""
        board = self._board("OX OX OX ")
        self.assertEqual(tictactoe.check_game_result(board), "O")

    def test_win_by_main_diagonal(self):
        """Победа по главной диагонали."""
        board = self._board("XOOOXXOOX")
        self.assertEqual(tictactoe.check_game_result(board), "X")

    def test_win_by_anti_diagonal(self):
        """Победа по побочной диагонали."""
        board = self._board("XXOXOXOX ")
        self.assertEqual(tictactoe.check_game_result(board), "O")

    def test_win_on_ninth_last_move(self):
        """Победа может быть достигнута на 9-м (последнем) ходе."""
        # X выигрывает по главной диагонали: клетки 1, 5 и 9.
        # Клетка 9 заполняется последней, поле к этому моменту полностью занято.
        board = self._board("XOOXXOXOX")
        self.assertEqual(tictactoe.check_game_result(board), "X")

    def test_draw_on_full_board_without_winner(self):
        """Полное поле без победителя — это ничья ('draw')."""
        board = self._board("XOXXOOOXX")
        self.assertEqual(tictactoe.check_game_result(board), "draw")


class TestValidateMode(unittest.TestCase):
    """Тесты выбора режима игры."""

    def test_mode_1_is_valid(self):
        """Режим '1' (игра вдвоём) возвращает число 1."""
        self.assertEqual(tictactoe.validate_mode("1"), 1)

    def test_mode_2_is_valid(self):
        """Режим '2' (игра против компьютера) возвращает число 2."""
        self.assertEqual(tictactoe.validate_mode("2"), 2)

    def test_mode_with_spaces_is_valid(self):
        """Пробелы вокруг цифры не мешают выбрать режим."""
        self.assertEqual(tictactoe.validate_mode(" 2 "), 2)

    def test_invalid_modes_are_rejected(self):
        """Буквы, пустая строка и числа кроме 1 и 2 отклоняются."""
        for bad_mode in ["0", "3", "10", "-1", "abc", "", "   ", "1.5"]:
            with self.subTest(bad_mode=bad_mode):
                with self.assertRaises(ValueError):
                    tictactoe.validate_mode(bad_mode)


class TestComputerMove(unittest.TestCase):
    """Тесты хода компьютера (символ O в случайную свободную клетку)."""

    def test_computer_move_places_o_in_only_free_cell(self):
        """Если свободна одна клетка, компьютер обязан походить в неё."""
        board = list("XOXXOOO X")
        index = tictactoe.computer_move(board)
        self.assertEqual(index, 7)
        self.assertEqual(board[7], "O")
        # Остальные клетки не должны измениться.
        self.assertEqual(board, list("XOXXOOOOX"))

    def test_computer_move_chooses_random_free_cell(self):
        """Компьютер ставит O только в одну из свободных клеток."""
        board = tictactoe.create_board()
        board[0] = "X"  # клетка 1 занята игроком
        free_cells = [i for i in range(9) if board[i] == " "]
        index = tictactoe.computer_move(board)
        self.assertIn(index, free_cells)
        self.assertEqual(board[index], "O")
        self.assertEqual(board[0], "X")
        # На поле должна появиться ровно одна новая буква O.
        self.assertEqual(board.count("O"), 1)
        self.assertEqual(board.count("X"), 1)

    def test_computer_move_on_full_board_raises(self):
        """Если свободных клеток нет, ход компьютера невозможен."""
        board = list("XOXXOOOXX")
        with self.assertRaises(ValueError):
            tictactoe.computer_move(board)


if __name__ == "__main__":
    unittest.main()
