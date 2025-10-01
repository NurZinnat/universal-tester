def deepseek_solution(filename, k):
    """
    Реализация задачи 1 на Python с использованием подхода динамического программирования
    Минимальное расстояние между соседними участками из единичных битов длиной не менее k
    """
    try:
        # Преобразуем k в целое число
        k = int(k)
    except (ValueError, TypeError):
        return -4  # недопустимое значение k
    
    if k == 0:
        return -4  # недопустимое значение k
    
    try:
        with open(filename, 'r') as f:
            numbers = []
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    num = int(line)
                    if num not in (0, 1):
                        return -2  # недопустимое значение в файле
                    numbers.append(num)
                except ValueError:
                    return -2  # ошибка чтения элемента
    except FileNotFoundError:
        return -1  # не удалось открыть файл
    except Exception:
        return -2  # ошибка чтения элемента
    
    if not numbers:
        return -3  # файл пустой
    
    # Инициализация переменных
    answer = 2147483647
    current_distance = 0
    current_length = 0
    last_length = 0
    in_ones_segment = False
    
    # Обработка первого элемента
    if numbers[0] == 1:
        current_length = 1
        in_ones_segment = True
    else:
        current_distance = 1
    
    # Обработка остальных элементов
    for i in range(1, len(numbers)):
        num = numbers[i]
        
        if num == 1:
            current_length += 1
            in_ones_segment = True
        else:
            if in_ones_segment:
                # Конец участка из единиц
                if last_length >= k and current_length >= k and current_distance < answer:
                    answer = current_distance
                
                last_length = current_length
                current_length = 0
                current_distance = 1
                in_ones_segment = False
            else:
                # Продолжение участка из нулей
                current_distance += 1
    
    # Проверка после обработки всех элементов
    if in_ones_segment:
        if last_length >= k and current_length >= k and current_distance < answer:
            answer = current_distance
    
    return answer if answer != 2147483647 else 2147483647