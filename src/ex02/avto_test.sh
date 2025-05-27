#!/bin/bash

# Тестирование скрипта stocks.py

# Цвета для вывода
RED='\033[0;31m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

# Функция для проверки вывода
test_output() {
    local input=$1
    local expected=$2
    local test_name=$3
    
    actual=$(python3 stock_prices.py $input 2>&1)
    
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

# Запуск тестов
echo "Запуск тестов для stocks.py..."

# Тест 1: Корректная компания (Apple)
test_output "Apple" "287.73" "Тест 1: Корректный запрос для Apple"

# Тест 2: Корректная компания (Netflix)
test_output "Netflix" "416.90" "Тест 2: Корректный запрос для Netflix"

# Тест 3: Компания с маленькой буквы (microsoft)
test_output "microsoft" "173.79" "Тест 3: Запрос с маленькой буквы"

# Тест 4: Неизвестная компания (Google)
test_output "Google" "Unknown company" "Тест 4: Неизвестная компания"

# Тест 5: Без аргументов
test_output "" "" "Тест 5: Без аргументов"

# Тест 6: Слишком много аргументов
test_output "Apple Tesla" "" "Тест 6: Больше одного аргумента"

# Итоговая статистика
passed=$(grep -c "PASSED" <<< "$(cat ${BASH_SOURCE[0]})")
failed=$(grep -c "FAILED" <<< "$(cat ${BASH_SOURCE[0]})")

echo
echo "Итоги тестирования:"
echo -e "${GREEN}Пройдено: $PASSED${NC}"
echo -e "${RED}Провалено: $FAILED${NC}"

# Возвращаем количество ошибок
exit $FAILED
