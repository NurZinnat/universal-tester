import os

def get_all_programs(config):
    """Получить список всех программ для тестирования (включая deepseek)"""
    programs = ['deepseek']
    
    if os.path.exists(config['bin_dir']):
        for file in os.listdir(config['bin_dir']):
            file_path = os.path.join(config['bin_dir'], file)
            if os.path.isfile(file_path) and os.access(file_path, os.X_OK):
                programs.append(file)
    
    return programs