#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Generator pełnych testów dla zadania: Równoległobok
Tworzy plik testy_rownoleglobok.txt z wszystkimi testami
"""

def generate_parallelogram(n, m):
    """Generuje równoległobok o wysokości n i szerokości m"""
    lines = []
    for i in range(n):
        spaces = ' ' * i
        stars = '*' * m
        lines.append(spaces + stars)
    return '\n'.join(lines)

# Definicja wszystkich testów
tests = [
    (5, 4),        # Para 1 - przykład
    (3, 1),        # Para 2 - przykład
    (1, 600),      # Para 3 - N=1, bardzo szerokie
    (1000, 1000),  # Para 4 - maksymalne N=M
    (1, 1),        # Para 5 - minimalne N=M
    (1, 5),        # Para 6 - N=1
    (5, 1),        # Para 7 - M=1
    (2, 3),        # Para 8 - małe N,M<=5
    (4, 2),        # Para 9 - małe N,M<=5
    (3, 3),        # Para 10 - małe N=M
    (1, 100),      # Para 11 - N=1, M=100
    (100, 1),      # Para 12 - M=1, N=100
    (50, 50),      # Para 13 - średnie N=M
    (10, 10),      # Para 14 - małe N=M
    (1, 1000),     # Para 15 - N=1, maksymalna szerokość
    (7, 3),        # Para 16 - N>M
    (3, 7),        # Para 17 - M>N
    (100, 100),    # Para 18 - średnie N=M
    (2, 2),        # Para 19 - minimalne N=M>1
    (4, 4),        # Para 20 - małe N=M
    (1, 50),       # Para 21 - N=1
    (50, 1),       # Para 22 - M=1
    (5, 5),        # Para 23 - małe N=M
    (8, 12),       # Para 24 - M>N
    (12, 8),       # Para 25 - N>M
    (1, 10),       # Para 26 - N=1
    (10, 1),       # Para 27 - M=1
    (3, 5),        # Para 28 - małe, M>N
    (5, 3),        # Para 29 - małe, N>M
    (500, 500),    # Para 30 - duże N=M
    (1, 2),        # Para 31 - N=1, małe M
    (2, 1),        # Para 32 - M=1, małe N
]

def generate_test_file(filename='testy_rownoleglobok.txt'):
    """Generuje pełny plik testów"""
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("TESTY - Równoległobok\n")
        f.write("=================\n\n")
        
        for idx, (n, m) in enumerate(tests, 1):
            print(f"Generuję test {idx}/32: N={n}, M={m}...")
            
            f.write(f"=== Para {idx} ===\n\n")
            f.write(f"WEJŚCIE:\n{n} {m}\n\n\n")
            f.write(f"WYJŚCIE:\n")
            f.write(generate_parallelogram(n, m))
            f.write('\n\n\n')
    
    print(f"\n✓ Plik {filename} został wygenerowany!")
    
    # Sprawdź rozmiar pliku
    import os
    file_size = os.path.getsize(filename)
    print(f"Rozmiar pliku: {file_size:,} bajtów ({file_size / 1024:.1f} KB)")

if __name__ == '__main__':
    generate_test_file()
    print("\nGotowe! Możesz teraz użyć pliku testy_rownoleglobok.txt")
