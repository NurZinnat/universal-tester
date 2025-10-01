import os
from common.test_runner_base import get_all_programs

def compare_two_programs(task_module, program1, program2, config):
    """Сравнение двух программ на всех тестах для конкретной задачи"""
    test_files = task_module.get_test_files(config)
    
    if not test_files:
        print("Нет тестовых файлов. Сначала выполните генерацию.")
        return False
    
    print(f"Сравнение {program1} vs {program2}")
    print(f"Найдено {len(test_files)} тестовых файлов")
    
    all_passed = True
    
    for test_file in test_files:
        # Получаем все возможные значения k для этого теста
        k_values = task_module.get_k_values(config, test_file)
        
        for k in k_values:
            test_args, args_desc = task_module.get_test_args(config, test_file, k)
            
            # Запускаем первую программу
            result1, error1, time1 = task_module.run_program(program1, *test_args, config)
            if error1:
                print(f"Ошибка в {program1}: {error1}")
                all_passed = False
                continue
            
            # Запускаем вторую программу
            result2, error2, time2 = task_module.run_program(program2, *test_args, config)
            if error2:
                print(f"Ошибка в {program2}: {error2}")
                all_passed = False
                continue
            
            # Сравниваем результаты
            if result1 == result2:
               time_diff = time1 - time2
               faster_program = program1 if time_diff < 0 else program2
               print(f"  {test_file}, {args_desc} - OK  time_diff = {abs(time_diff):.4f}с ({faster_program} быстрее)")
            else:
                print(f"  {test_file}, {args_desc} - ERROR")
                print(f"    {program1}: {result1}")
                print(f"    {program2}: {result2}")
                all_passed = False
    
    if all_passed:
        print(f"✓ {program1} и {program2} полностью совпали")
    else:
        print(f"✗ {program1} и {program2} имеют расхождения")
    
    return all_passed

def compare_all_programs(task_module, config):
    """Сравнение всех программ друг с другом для конкретной задачи"""
    programs = get_all_programs(config)
    
    if len(programs) < 2:
        print("Нужно как минимум 2 программы для сравнения")
        return
    
    print(f"Найдено программ: {len(programs)}")
    print("Программы:", ", ".join(programs))
    print("\nНачинаем полное сравнение...")
    
    # Матрица совместимости
    compatibility = {}
    for program in programs:
        compatibility[program] = set()
    
    # Сравниваем каждую с каждой
    total_comparisons = len(programs) * (len(programs) - 1) // 2
    current_comparison = 0
    
    for i in range(len(programs)):
        for j in range(i + 1, len(programs)):
            current_comparison += 1
            program1 = programs[i]
            program2 = programs[j]
            
            print(f"\n[{current_comparison}/{total_comparisons}] Сравнение: {program1} vs {program2}")
            print("=" * 50)
            
            if compare_two_programs(task_module, program1, program2, config):
                compatibility[program1].add(program2)
                compatibility[program2].add(program1)
    
    # Анализируем группы идентичных программ
    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ ГРУППИРОВКИ:")
    print("=" * 60)
    
    visited = set()
    groups = []
    
    for program in programs:
        if program not in visited:
            # Находим все программы, идентичные текущей
            group = {program}
            group.update(compatibility[program])
            
            # Добавляем все транзитивно совместимые программы
            added_new = True
            while added_new:
                added_new = False
                for p in list(group):
                    for compatible_p in compatibility[p]:
                        if compatible_p not in group:
                            group.add(compatible_p)
                            added_new = True
            
            groups.append(group)
            visited.update(group)
    
    # Выводим группы
    for i, group in enumerate(groups):
        if len(group) > 1:
            print(f"Группа {i + 1} (идентичные программы):")
            for program in sorted(group):
                print(f"  ✓ {program}")
        else:
            print(f"Уникальная программа: {list(group)[0]}")
    
    # Статистика
    print(f"\nСтатистика:")
    print(f"Всего программ: {len(programs)}")
    print(f"Групп идентичных программ: {len([g for g in groups if len(g) > 1])}")
    print(f"Уникальных программ: {len([g for g in groups if len(g) == 1])}")