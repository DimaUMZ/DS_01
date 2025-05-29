#!/bin/bash

# Функция для сравнения вывода программы с ожидаемым результатом
run_test() {
    local input="$1"
    local expected_output="$2"
    local test_name="$3"
    
    echo -n "Тест '$test_name'... "
    
    actual_output=$(python3 all_stocks.py "$input" 2>&1)
    
    if [ "$actual_output" == "$expected_output" ]; then
        echo -e "\033[32mOK\033[0m"
    else
        echo -e "\033[31mFAIL\033[0m"
        echo "Ожидаемый вывод:"
        echo "$expected_output"
        echo "Фактический вывод:"
        echo "$actual_output"
    fi
}

# Тест 1: Корректный ввод с разными регистрами и пробелами
run_test 'TSLA , aPPle, Facebook' \
"TSLA is a ticker symbol for Tesla
Apple stock price is 287.73
Facebook is an unknown company or an unknown ticker symbol" \
"Корректный ввод с разными регистрами"

# Тест 2: Двойные запятые (не должно быть вывода)
run_test 'TSLA,, apple' "" "Двойные запятые"

# Тест 3: Запятая с пробелом (не должно быть вывода)
run_test 'TSLA, , apple' "" "Запятая с пробелом"

# Тест 4: Нет аргументов (не должно быть вывода)
run_test "" "" "Нет аргументов"

# Тест 5: Только неизвестные компании
run_test 'Amazon,Google' \
"Amazon is an unknown company or an unknown ticker symbol
Google is an unknown company or an unknown ticker symbol" \
"Только неизвестные компании"

# Тест 6: Смешанный случай
run_test 'msft, NOKIA, unknown' \
"MSFT is a ticker symbol for Microsoft
Nokia stock price is 3.37
unknown is an unknown company or an unknown ticker symbol" \
"Смешанный случай"

echo "Тестирование завершено"
