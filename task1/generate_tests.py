import os
import random

def generate_test_files(config):
    """Генерация тестовых файлов для задачи 1"""
    task_config = config['tasks'][1]
    print(f"Генерация {task_config['num_tests']} тестовых файлов для задачи 1...")
    
    # Создаем директорию для тестов задачи 1
    os.makedirs(task_config['tests_dir'], exist_ok=True)
    
    for i in range(task_config['num_tests']):
        filename = os.path.join(task_config['tests_dir'], f"test_{i:02d}.txt")
        
        # Генерируем случайную длину последовательности
        total_length = random.randint(task_config['sequence_length_min'], task_config['sequence_length_max'])
        
        # Генерируем последовательность с чередующимися участками 0 и 1
        sequence = []
        current_bit = random.randint(0, 1)  # Начинаем случайно с 0 или 1
        current_length = 0
        
        while current_length < total_length:
            # Генерируем длину текущего сегмента
            segment_len = random.randint(task_config['segment_length_min'], task_config['segment_length_max'])
            
            # Не превышаем общую длину
            if current_length + segment_len > total_length:
                segment_len = total_length - current_length
            
            # Добавляем сегмент из одинаковых битов
            sequence.extend([current_bit] * segment_len)
            current_length += segment_len
            
            # Переключаем бит для следующего сегмента
            current_bit = 1 - current_bit
        
        # Записываем в файл
        with open(filename, 'w') as f:
            for num in sequence:
                f.write(f"{num}\n")
        
        print(f"Создан файл: {filename} (длина: {len(sequence)})")
    
    print("Генерация завершена")