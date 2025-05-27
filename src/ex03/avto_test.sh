#!/bin/bash

# Тестирование скрипта ticker_symbols.py

# Цвета для вывода
RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

# Счетчики тестов
PASSED=0
FAILED=0

# Функция для проверки вывода
test_output() {
    local input=$1
    local expected=$2
    local test_name=$3
    
    actual=$(python3 ticker_symbols.py $input 2>&1)
    
    if [[ "$actual" == "$expected" ]]; then
        echo -e "${GREEN}PASSED${NC} - $test_name"
        ((PASSED++))
        return 0
    else
        echo -e "${RED}FAILED${NC} - $test_name"
        echo "  Expected: '$expected'"
        echo "  Got:      '$actual'"
        ((FAILED++))
        return 1
    fi
}

# Проверка кода возврата
test_exit_code() {
    local input=$1
    local expected_code=$2
    local test_name=$3
    
    python3 ticker_symbols.py $input >/dev/null 2>&1
    actual_code=$?
    
    if [ $actual_code -eq $expected_code ]; then
        echo -e "${GREEN}PASSED${NC} - $test_name"
        ((PASSED++))
        return 0
    else
        echo -e "${RED}FAILED${NC} - $test_name"
        echo "  Expected exit code: $expected_code"
        echo "  Got exit code: $actual_code"
        ((FAILED++))
        return 1
    fi
}

# Запуск тестов
echo "Запуск тестов для ticker_symbols.py..."

# Тест 1: Корректный тикер (AAPL)
test_output "AAPL" "Apple 287.73" "Тест 1: Корректный тикер AAPL"

# Тест 2: Корректный тикер (NFLX)
test_output "NFLX" "Netflix 416.90" "Тест 2: Корректный тикер NFLX"

# Тест 3: Тикер в нижнем регистре (tsla)
test_output "tsla" "Tesla 724.88" "Тест 3: Тикер в нижнем регистре"

# Тест 4: Неизвестный тикер (FB)
test_output "FB" "Unknown company" "Тест 4: Неизвестный тикер"

# Тест 5: Без аргументов
test_exit_code "" 0 "Тест 5: Нет аргументов"

# Тест 6: Слишком много аргументов (TSLA AAPL)
test_exit_code "TSLA AAPL" 0 "Тест 6: Много аргументов"

# Проверка форматирования цены (должно быть 2 знака после точки)
echo -n "Тест 7: Проверка форматирования цены... "
output=$(python3 ticker_symbols.py NOK)
if [[ "$output" == "Nokia 3.37" ]]; then
    echo -e "${GREEN}PASSED${NC}"
    ((PASSED++))
else
    echo -e "${RED}FAILED${NC}"
    echo "  Expected: 'Nokia 3.37'"
    echo "  Got: '$output'"
    ((FAILED++))
fi

# Итоговая статистика
echo
echo "Итоги тестирования:"
echo -e "${GREEN}Пройдено: $PASSED${NC}"
echo -e "${RED}Провалено: $FAILED${NC}"

# Возвращаем количество ошибок
exit $FAILED