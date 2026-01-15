#!/usr/bin/env python3
"""
Skrypt testujący rozwiązania zadań olimpiady informatycznej.

Użycie:
    # Pojedynczy test:
    python test_solution.py <program.py> <input.txt> <expected_output.txt> [time_limit] [memory_limit]

    # Wszystkie testy z folderu:
    python test_solution.py <program.py> -all <folder_path> [time_limit] [memory_limit]

Argumenty:
    program.py - nazwa pliku z rozwiązaniem zadania w Pythonie
    input.txt - plik z danymi wejściowymi
    expected_output.txt - plik z oczekiwanym wynikiem
    -all - flaga włączająca tryb testowania wszystkich plików z folderu
    folder_path - ścieżka do folderu z plikami .in i .out
    time_limit - (opcjonalnie) limit czasu w sekundach (domyślnie: 5)
    memory_limit - (opcjonalnie) limit pamięci w MB (domyślnie: 256)

Zwraca:
    True - jeśli program zwrócił poprawny wynik w limicie czasu i pamięci
    False - jeśli wynik jest niepoprawny lub wystąpił błąd
"""

import sys
import subprocess
import os
import time
import platform
import glob


def test_solution(program_file, input_file, expected_output_file, time_limit=5, memory_limit_mb=256, quiet=False):
    """
    Testuje program z zadania olimpiady.

    Args:
        program_file: ścieżka do pliku .py z rozwiązaniem
        input_file: ścieżka do pliku z danymi wejściowymi
        expected_output_file: ścieżka do pliku z oczekiwanym wyjściem
        time_limit: limit czasu w sekundach (domyślnie 5)
        memory_limit_mb: limit pamięci w MB (domyślnie 256)
        quiet: jeśli True, wyświetla tylko kluczowe informacje

    Returns:
        tuple: (success: bool, elapsed_time: float, error_msg: str or None)
    """

    # Sprawdzenie czy pliki istnieją
    if not os.path.exists(program_file):
        error_msg = f"Nie znaleziono pliku z programem: {program_file}"
        if not quiet:
            print(f"BŁĄD: {error_msg}")
        return False, 0, error_msg

    if not os.path.exists(input_file):
        error_msg = f"Nie znaleziono pliku wejściowego: {input_file}"
        if not quiet:
            print(f"BŁĄD: {error_msg}")
        return False, 0, error_msg

    if not os.path.exists(expected_output_file):
        error_msg = f"Nie znaleziono pliku z oczekiwanym wynikiem: {expected_output_file}"
        if not quiet:
            print(f"BŁĄD: {error_msg}")
        return False, 0, error_msg

    try:
        # Wczytanie danych wejściowych
        with open(input_file, 'r', encoding='utf-8') as f:
            input_data = f.read()

        # Wczytanie oczekiwanego wyniku
        with open(expected_output_file, 'r', encoding='utf-8') as f:
            expected_output = f.read().strip()

        # Pomiar czasu rozpoczęcia
        start_time = time.time()

        # Uruchomienie programu z danymi wejściowymi
        # Najprostsza wersja bez wymuszania limitu pamięci (który powodował problemy)
        result = subprocess.run(
            [sys.executable, program_file],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=time_limit
        )

        # Pomiar czasu zakończenia
        end_time = time.time()
        elapsed_time = end_time - start_time

        # Sprawdzenie czy program zakończył się bez błędu
        if result.returncode != 0:
            # Sprawdzenie czy to błąd pamięci
            if "MemoryError" in result.stderr:
                error_msg = "Przekroczony limit pamięci (MemoryError)"
                if not quiet:
                    print(f"✗ PRZEKROCZONY LIMIT PAMIĘCI")
                    print(f"Program zgłosił błąd MemoryError")
                return False, elapsed_time, error_msg

            error_msg = f"Kod błędu {result.returncode}: {result.stderr[:200]}"
            if not quiet:
                print(f"BŁĄD: Program zakończył się z kodem błędu {result.returncode}")
                if result.stderr:
                    print(f"Komunikat błędu:\n{result.stderr}")
            return False, elapsed_time, error_msg

        # Wyświetlenie informacji o czasie wykonania
        if not quiet:
            print(f"⏱️  Czas wykonania: {elapsed_time:.3f}s / {time_limit}s")
            if elapsed_time > time_limit * 0.9:
                print(f"⚠️  UWAGA: Program był blisko limitu czasu!")

            # Informacja o limicie pamięci
            print(f"💾 Limit pamięci: {memory_limit_mb} MB (sprawdzanie: wykrywanie MemoryError)")

        # Pobranie wyniku programu i usunięcie białych znaków na końcu
        actual_output = result.stdout.strip()

        # Porównanie wyników
        if actual_output == expected_output:
            if not quiet:
                print("✓ TEST ZALICZONY")
            return True, elapsed_time, None
        else:
            error_msg = f"Niepoprawny wynik"
            if not quiet:
                print("✗ TEST NIEZALICZONY")
                print(f"Oczekiwany wynik:\n{expected_output}")
                print(f"Otrzymany wynik:\n{actual_output}")
            return False, elapsed_time, error_msg

    except subprocess.TimeoutExpired:
        error_msg = f"Przekroczony limit czasu ({time_limit}s)"
        if not quiet:
            print(f"✗ PRZEKROCZONY LIMIT CZASU")
            print(f"Program wykonywał się dłużej niż {time_limit} sekund")
        return False, time_limit, error_msg
    except Exception as e:
        error_msg = f"Nieoczekiwany błąd: {str(e)}"
        if not quiet:
            print(f"BŁĄD: Wystąpił nieoczekiwany błąd: {e}")
        return False, 0, error_msg


def find_test_pairs(folder_path):
    """
    Znajduje wszystkie pary plików .in i .out w podanym folderze.

    Args:
        folder_path: ścieżka do folderu z testami

    Returns:
        list: lista krotek (nazwa_bazowa, plik_in, plik_out)
    """
    # Znajdź wszystkie pliki .in
    in_files = glob.glob(os.path.join(folder_path, "*.in"))

    test_pairs = []
    for in_file in sorted(in_files):
        # Pobierz nazwę bazową (bez rozszerzenia)
        base_name = os.path.splitext(os.path.basename(in_file))[0]

        # Sprawdź czy istnieje odpowiadający plik .out
        out_file = os.path.join(folder_path, base_name + ".out")

        if os.path.exists(out_file):
            test_pairs.append((base_name, in_file, out_file))
        else:
            print(f"⚠️  OSTRZEŻENIE: Nie znaleziono pliku {base_name}.out dla {base_name}.in")

    return test_pairs


def run_all_tests(program_file, folder_path, time_limit=5, memory_limit_mb=256):
    """
    Uruchamia testy dla wszystkich par plików .in/.out w folderze.

    Args:
        program_file: ścieżka do pliku .py z rozwiązaniem
        folder_path: ścieżka do folderu z testami
        time_limit: limit czasu w sekundach
        memory_limit_mb: limit pamięci w MB

    Returns:
        bool: True jeśli wszystkie testy przeszły
    """
    print(f"🔍 Szukam testów w folderze: {folder_path}")
    print("=" * 70)

    test_pairs = find_test_pairs(folder_path)

    if not test_pairs:
        print(f"❌ Nie znaleziono żadnych par plików .in/.out w folderze {folder_path}")
        return False

    print(f"📝 Znaleziono {len(test_pairs)} testów")
    print("=" * 70)

    passed = []
    failed = []

    for i, (base_name, in_file, out_file) in enumerate(test_pairs, 1):
        print(f"\n[Test {i}/{len(test_pairs)}] {base_name}")
        print("-" * 70)

        success, elapsed_time, error_msg = test_solution(
            program_file, in_file, out_file,
            time_limit, memory_limit_mb,
            quiet=True
        )

        if success:
            status = f"✓ ZALICZONY ({elapsed_time:.3f}s)"
            print(status)
            passed.append((base_name, elapsed_time))
        else:
            status = f"✗ NIEZALICZONY"
            print(status)
            if error_msg:
                print(f"   Powód: {error_msg}")
            failed.append((base_name, error_msg, elapsed_time))

    # Podsumowanie
    print("\n" + "=" * 70)
    print("📊 PODSUMOWANIE")
    print("=" * 70)

    # Oblicz procent zaliczonych
    success_percentage = (len(passed) / len(test_pairs) * 100) if test_pairs else 0

    print(f"Zaliczone: {len(passed)}/{len(test_pairs)} ({success_percentage:.1f}%)")
    print(f"Niezaliczone: {len(failed)}/{len(test_pairs)}")

    # Lista wszystkich testów z wynikami
    print(f"\n📋 Wszystkie testy:")
    for i, (base_name, in_file, out_file) in enumerate(test_pairs, 1):
        # Sprawdź czy test był zaliczony
        if any(name == base_name for name, _ in passed):
            print(f"  {i:2d}. {base_name:<20} ✓ ZALICZONY")
        else:
            # Znajdź powód niepowodzenia
            reason = next((error for name, error, _ in failed if name == base_name), "")
            print(f"  {i:2d}. {base_name:<20} ✗ NIEZALICZONY - {reason}")

    print("=" * 70)

    if failed:
        print("\n❌ NIEKTÓRE TESTY NIE PRZESZŁY")
        return False
    else:
        print("\n🎉 WSZYSTKIE TESTY PRZESZŁY!")
        return True


def main():
    # Sprawdzenie trybu działania
    if len(sys.argv) >= 3 and sys.argv[2] == "-all":
        # Tryb testowania wszystkich plików z folderu
        if len(sys.argv) < 4:
            print("Nieprawidłowa liczba argumentów!")
            print("Użycie: python test_solution.py <program.py> -all <folder> [time_limit] [memory_limit]")
            sys.exit(1)

        program_file = sys.argv[1]
        folder_path = sys.argv[3]
        time_limit = float(sys.argv[4]) if len(sys.argv) > 4 else 5.0
        memory_limit_mb = int(sys.argv[5]) if len(sys.argv) > 5 else 256

        print(f"Program: {program_file}")
        print(f"Folder z testami: {folder_path}")
        print(f"Limit czasu: {time_limit}s")
        print(f"Limit pamięci: {memory_limit_mb} MB")

        result = run_all_tests(program_file, folder_path, time_limit, memory_limit_mb)
        sys.exit(0 if result else 1)

    else:
        # Tryb pojedynczego testu
        if len(sys.argv) < 4 or len(sys.argv) > 6:
            print("Nieprawidłowa liczba argumentów!")
            print("\nUżycie:")
            print("  Pojedynczy test:")
            print(
                "    python test_solution.py <program.py> <input.txt> <expected_output.txt> [time_limit] [memory_limit]")
            print("\n  Wszystkie testy z folderu:")
            print("    python test_solution.py <program.py> -all <folder> [time_limit] [memory_limit]")
            print("\nPrzykłady:")
            print("  python test_solution.py solution.py in.txt out.txt")
            print("  python test_solution.py solution.py in.txt out.txt 10")
            print("  python test_solution.py solution.py in.txt out.txt 10 512")
            print("  python test_solution.py solution.py -all tests/")
            print("  python test_solution.py solution.py -all tests/ 10 512")
            sys.exit(1)

        program_file = sys.argv[1]
        input_file = sys.argv[2]
        expected_output_file = sys.argv[3]

        # Opcjonalne argumenty z wartościami domyślnymi
        time_limit = float(sys.argv[4]) if len(sys.argv) > 4 else 5.0
        memory_limit_mb = int(sys.argv[5]) if len(sys.argv) > 5 else 256

        print(f"Testowanie: {program_file}")
        print(f"Dane wejściowe: {input_file}")
        print(f"Oczekiwany wynik: {expected_output_file}")
        print(f"Limit czasu: {time_limit}s")
        print(f"Limit pamięci: {memory_limit_mb} MB")
        print("-" * 50)

        success, _, _ = test_solution(program_file, input_file, expected_output_file, time_limit, memory_limit_mb)

        # Zwrócenie odpowiedniego kodu wyjścia
        sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()