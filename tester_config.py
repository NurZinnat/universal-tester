# Конфигурация тестировщика для всех задач
CONFIG = {
    'bin_dir': 'bin',
    'tasks': {
        1: {
            'description': 'Последовательности: минимальное расстояние между участками из единиц',
            'tests_dir': 'tests/task1',
            'num_tests': 100, #колчисетво тестов
            'k_range_start': 1, # каждый тествоый файд прогоняется с этим диапазоном k
            'k_range_end': 20,  #
            'sequence_length_min': 10, # минимальная длина последовательности
            'sequence_length_max': 100,# максимальная длина последовательности
            'segment_length_min': 1,   # минимальная длина сегмента(0 или 1)
            'segment_length_max': 8    # максимальная длина сегмента (0 или 1)
        },
        2: {
            'description': 'Последовательности: проверка полусуммы',
            'tests_dir': 'tests/task2',
            'num_tests': 10,
            'sequence_length_min': 5,
            'sequence_length_max': 50,
            'value_range_min': -100.0,
            'value_range_max': 100.0
        },
        3: {
            'description': 'Последовательности: проверка типа прогрессии',
            'tests_dir': 'tests/task3',
            'num_tests': 10,
            'sequence_length_min': 3,
            'sequence_length_max': 30,
            'value_range_min': -50.0,
            'value_range_max': 50.0
        },
        4: {
            'description': 'Последовательности: среднее квадратическое отклонение',
            'tests_dir': 'tests/task4',
            'num_tests': 10,
            'sequence_length_min': 5,
            'sequence_length_max': 30,
            'value_range_min': 0.0,
            'value_range_max': 100.0
        },
        5: {
            'description': 'Массивы: циклический сдвиг',
            'tests_dir': 'tests/task5',
            'num_tests': 10,
            'array_length_min': 5,
            'array_length_max': 20,
            'value_range_min': -100.0,
            'value_range_max': 100.0,
            'k_range_start': -5,
            'k_range_end': 5
        },
        6: {
            'description': 'Массивы: удаление элементов',
            'tests_dir': 'tests/task6',
            'num_tests': 10,
            'array_length_min': 10,
            'array_length_max': 30,
            'value_range_min': 0.0,
            'value_range_max': 100.0,
            'k_range_start': 2,
            'k_range_end': 5
        },
        7: {
            'description': 'Массивы: поиск подпоследовательности',
            'tests_dir': 'tests/task7',
            'num_tests': 10,
            'array_length_min': 3,
            'array_length_max': 10,
            'sequence_length_min': 20,
            'sequence_length_max': 50,
            'value_range_min': 0.0,
            'value_range_max': 10.0
        },
        8: {
            'description': 'Массивы: слияние массивов',
            'tests_dir': 'tests/task8',
            'num_tests': 10,
            'array_a_length_min': 5,
            'array_a_length_max': 15,
            'array_b_length_min': 5,
            'array_b_length_max': 15,
            'value_range_min': 0.0,
            'value_range_max': 100.0
        }
    }
}