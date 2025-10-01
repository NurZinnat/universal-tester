import os
import time
import subprocess
from task1.deepseek_solution import deepseek_solution

def run_program(program, test_file, k, config):
    """Запуск программы для задачи 1"""
    try:
        # Если программа deepseek, используем нашу Python реализацию
        if program == 'deepseek':
            start_time = time.time()
            result = deepseek_solution(test_file, k)
            end_time = time.time()
            return result, None, end_time - start_time
        
        # Если программа в каталоге bin
        program_path = os.path.join(config['bin_dir'], program)
            
        start_time = time.time()
        process_result = subprocess.run(
            [program_path, test_file, str(k)],
            capture_output=True,
            text=True,
            timeout=10
        )
        end_time = time.time()
        
        if process_result.returncode < 0:
            return None, f"Ошибка выполнения: {process_result.stderr}", end_time - start_time
        
        # Парсим результат
        try:
            output = int(process_result.stdout.strip())
            return output, None, end_time - start_time
        except ValueError:
            return None, f"Некорректный вывод: {process_result.stdout}", end_time - start_time
            
    except subprocess.TimeoutExpired:
        return None, "Таймаут выполнения", 0
    except Exception as e:
        return None, f"Ошибка запуска: {str(e)}", 0

def get_test_files(config):
    """Получить список тестовых файлов для задачи 1"""
    task_config = config['tasks'][1]
    if not os.path.exists(task_config['tests_dir']):
        return []
    
    test_files = sorted([f for f in os.listdir(task_config['tests_dir']) 
                        if f.startswith('test_') and f.endswith('.txt')])
    return test_files

def get_k_values(config, test_file):
    """Получить все значения k для тестирования"""
    task_config = config['tasks'][1]
    return range(task_config['k_range_start'], task_config['k_range_end'] + 1)

def get_test_args(config, test_file, k):
    """Получить аргументы для теста задачи 1 с конкретным k"""
    task_config = config['tasks'][1]
    test_path = os.path.join(task_config['tests_dir'], test_file)
    
    return [test_path, str(k)], f"k={k}"