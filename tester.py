#!/usr/bin/env python3

import sys
import os
import importlib
from pathlib import Path
from tester_config import CONFIG

def load_task_module(task_number):
    """Динамически загружает модуль для конкретной задачи"""
    try:
        module_name = f"task{task_number}"
        return importlib.import_module(module_name)
    except ImportError as e:
        print(f"Ошибка: Модуль для задачи {task_number} не найден: {e}")
        return None

def print_usage():
    """Вывод справки по использованию"""
    print("Использование:")
    print("  python3 tester.py <номер_задачи> generate")
    print("  python3 tester.py <номер_задачи> compare <prog1> <prog2>")
    print("  python3 tester.py <номер_задачи> compare all")
    print("\nНомера задач:")
    for i in range(1, 9):
        print(f"  {i} - {CONFIG['tasks'][i].get('description', 'Описание отсутствует')}")
    print("\nПримеры:")
    print("  python3 tester.py 1 generate")
    print("  python3 tester.py 1 compare student1.out deepseek")
    print("  python3 tester.py 1 compare all")

def main():
    if len(sys.argv) < 3:
        print_usage()
        return
    
    try:
        task_number = int(sys.argv[1])
    except ValueError:
        print("Ошибка: номер задачи должен быть числом")
        print_usage()
        return
    
    if task_number < 1 or task_number > 8:
        print(f"Ошибка: номер задачи должен быть от 1 до 8")
        print_usage()
        return
    
    # Загружаем модуль для задачи
    task_module = load_task_module(task_number)
    if task_module is None:
        return
    
    command = sys.argv[2]
    
    # Создаем bin директорию если нужно
    Path(CONFIG['bin_dir']).mkdir(exist_ok=True)
    
    if command == 'generate':
        if hasattr(task_module, 'generate_test_files'):
            task_module.generate_test_files(CONFIG)
        else:
            print(f"Генерация тестов для задачи {task_number} еще не реализована")
        
    elif command == 'compare':
        if len(sys.argv) == 3:
            print("Ошибка: для compare нужно указать программы")
            print_usage()
            return
            
        if sys.argv[3] == 'all':
            from common.comparison import compare_all_programs
            compare_all_programs(task_module, CONFIG)
        else:
            if len(sys.argv) != 5:
                print("Ошибка: для сравнения двух программ укажите оба имени")
                print_usage()
                return
            
            from common.comparison import compare_two_programs
            program1 = sys.argv[3]
            program2 = sys.argv[4]
            compare_two_programs(task_module, program1, program2, CONFIG)
        
    else:
        print(f"Неизвестная команда: {command}")
        print_usage()

if __name__ == "__main__":
    main()