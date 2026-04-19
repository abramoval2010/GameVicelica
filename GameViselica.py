import random
import os
from typing import Set, List, Optional


class HangmanGame:
    """Класс игры Виселица - сохранение"""

    # Стадии виселицы (визуальное представление прогресса)
    HANGMAN_STAGES = [
        """
           -----
           |   |
               |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        =========
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        =========
        """
    ]

    def __init__(self, words_file: str = "words.txt"):
        """ Инициализация игры."""
        self.words_file = words_file
        self.words_list = []
        self.current_word = ""
        self.guessed_letters: Set[str] = set()
        self.wrong_guesses: Set[str] = set()
        self.max_attempts = 6
        self.remaining_attempts = self.max_attempts

    def load_words(self) -> bool:
        """ Загрузка слов из файла.  """
        try:
            if not os.path.exists(self.words_file):
                # Создаем файл с примерами слов, если он не существует
                self._create_sample_words_file()

            with open(self.words_file, 'r', encoding='utf-8') as file:
                self.words_list = [line.strip().lower() for line in file if line.strip()]

            if not self.words_list:
                print("❌ Файл со словами пуст. Добавьте слова в файл words.txt")
                return False

            return True

        except Exception as e:
            print(f"❌ Ошибка при загрузке слов: {e}")
            return False

    def _create_sample_words_file(self):
        """Создает файл со словами-примерами, если он отсутствует."""
        sample_words = [
            "программирование",
            "компьютер",
            "виселица",
            "алгоритм",
            "разработка",
            "питон",
            "функция",
            "переменная",
            "цикл",
            "условие"
        ]

        try:
            with open(self.words_file, 'w', encoding='utf-8') as file:
                for word in sample_words:
                    file.write(word + '\n')
            print(f"✅ Создан файл {self.words_file} со словами-примерами")
        except Exception as e:
            print(f"❌ Ошибка при создании файла слов: {e}")

    def choose_random_word(self) -> bool:
        """Выбирает случайное слово из списка."""
        if not self.words_list:
            return False

        self.current_word = random.choice(self.words_list)
        return True

    def reset_game(self):
        """Сбрасывает состояние игры для новой попытки."""
        self.guessed_letters.clear()
        self.wrong_guesses.clear()
        self.remaining_attempts = self.max_attempts

    def get_word_display(self) -> str:
        """ Возвращает текущее состояние угаданного слова. """
        display_chars = []
        for char in self.current_word:
            if char in self.guessed_letters:
                display_chars.append(char)
            else:
                display_chars.append('_')
        return ' '.join(display_chars)

    def get_used_letters_display(self) -> str:
        """Возвращает строку с использованными буквами."""
        all_guessed = sorted(self.guessed_letters.union(self.wrong_guesses))
        if not all_guessed:
            return "Пока ничего"
        return ', '.join(all_guessed)

    def is_valid_guess(self, guess: str) -> tuple:
        """  Проверяет корректность ввода. """
        if len(guess) != 1:
            return False, "Введите только одну букву!"

        if not guess.isalpha():
            return False, "Введите букву русского алфавита!"

        if guess in self.guessed_letters or guess in self.wrong_guesses:
            return False, f"Вы уже использовали букву '{guess}'!"

        return True, ""

    def make_guess(self, letter: str) -> bool:
        """ Обрабатывает попытку угадать букву."""
        if letter in self.current_word:
            self.guessed_letters.add(letter)
            return True
        else:
            self.wrong_guesses.add(letter)
            self.remaining_attempts -= 1
            return False

    def is_word_guessed(self) -> bool:
        """Проверяет, угадано ли все слово."""
        return all(char in self.guessed_letters for char in self.current_word)

    def is_game_over(self) -> bool:
        """ Проверяет, закончилась ли игра (проигрыш)"""
        return self.remaining_attempts <= 0

    def display_game_state(self):
        """Отображает текущее состояние игры в консоли."""
        os.system('cls' if os.name == 'nt' else 'clear')  # Очистка консоли

        print("\n" + "=" * 60)
        print("🎮 ИГРА ВИСЕЛИЦА 🎮")
        print("=" * 60)

        # Отображение виселицы
        stage_index = self.max_attempts - self.remaining_attempts
        if stage_index < len(self.HANGMAN_STAGES):
            print(self.HANGMAN_STAGES[stage_index])

        # Отображение слова
        print(f"\n📝 Слово: {self.get_word_display()}")
        print(f"\n💡 Количество букв в слове: {len(self.current_word)}")

        # Отображение использованных букв
        print(f"\n📖 Использованные буквы: {self.get_used_letters_display()}")

        # Отображение оставшихся попыток
        print(f"\n❤️ Осталось попыток: {self.remaining_attempts}")

        # Отображение неправильных букв
        if self.wrong_guesses:
            print(f"❌ Неправильные буквы: {', '.join(sorted(self.wrong_guesses))}")

        print("\n" + "-" * 60)

    def play(self) -> bool:
        """Запускает игровой процесс для одного раунда. """
        self.reset_game()

        if not self.choose_random_word():
            print("❌ Не удалось выбрать слово для игры")
            return False

        print(f"\n🎯 Загадано слово из {len(self.current_word)} букв!")

        while not self.is_game_over() and not self.is_word_guessed():
            self.display_game_state()

            # Ввод буквы
            while True:
                guess = input("\n🔤 Введите букву: ").strip().lower()
                is_valid, error_msg = self.is_valid_guess(guess)
                if is_valid:
                    break
                print(f"⚠️ {error_msg}")

            # Обработка попытки
            is_correct = self.make_guess(guess)

            if is_correct:
                print(f"\n✅ Отлично! Буква '{guess}' есть в слове!")
                if self.is_word_guessed():
                    break
            else:
                print(f"\n❌ Увы! Буквы '{guess}' нет в слове!")

            input("\nНажмите Enter для продолжения...")

        # Конец игры - показываем финальное состояние
        self.display_game_state()

        if self.is_word_guessed():
            print("\n" + "=" * 60)
            print("🎉 ПОЗДРАВЛЯЮ! ВЫ ВЫИГРАЛИ! 🎉")
            print(f"Слово: {self.current_word.upper()}")
            print("=" * 60)
            return True
        else:
            print("\n" + "=" * 60)
            print("💀 ИГРА ОКОНЧЕНА! ВЫ ПРОИГРАЛИ! 💀")
            print(f"Загаданное слово было: {self.current_word.upper()}")
            print("=" * 60)
            return False


def main():
    """Основная функция игры."""
    print("\n" + "=" * 60)
    print(" ДОБРО ПОЖАЛОВАТЬ В ИГРУ 'ВИСЕЛИЦА' ")
    print("=" * 60)
    print("\nПравила игры:")
    print("- Компьютер загадывает случайное слово")
    print("- Вы должны угадать слово по буквам")
    print("- У вас есть 6 попыток на ошибки")
    print("- Каждая неверная буква приближает вас к поражению")
    print("- Для победы угадайте все буквы слова")
    print("=" * 60)

    # Инициализация игры
    game = HangmanGame("words.txt")

    if not game.load_words():
        print("\n❌ Не удалось загрузить словарь. Игра не может быть запущена.")
        return

    games_played = 0
    games_won = 0

    while True:
        games_played += 1
        print(f"\n📊 Раунд {games_played}")

        # Запуск игрового раунда
        if game.play():
            games_won += 1

        print(f"\n📈 Статистика: Выиграно {games_won} из {games_played} игр ({games_won / games_played * 100:.1f}%)")

        # Запрос на повторную игру
        while True:
            play_again = input("\n🔄 Хотите сыграть еще раз? (да/нет): ").strip().lower()
            if play_again in ['да', 'нет', 'yes', 'no', 'y', 'n', 'д', 'н']:
                break
            print("Пожалуйста, введите 'да' или 'нет'")

        if play_again in ['нет', 'no', 'n', 'н']:
            print("\n" + "=" * 60)
            print(f"👋 Спасибо за игру! Ваш результат: {games_won} побед из {games_played}")
            print("=" * 60)
            break

        # Сброс состояния для новой игры
        print("\n🔄 Начинаем новый раунд...")
        input("Нажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Игра прервана пользователем. До свидания!")
    except Exception as err:
        print(f"\n Произошла ошибка: {err}")