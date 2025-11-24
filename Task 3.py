import os
from typing import List, Tuple

def read_file_line_count(file_path: str) -> Tuple[str, int, List[str]]:
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    return os.path.basename(file_path), len(lines), lines


def merge_files_sorted(output_file: str, input_files: List[str]) -> None:
    files_data = []
    for file_path in input_files:
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"Файл не найден: {file_path}")
        file_info = read_file_line_count(file_path)
        files_data.append(file_info)

    files_data.sort(key=lambda x: x[1])

    with open(output_file, 'w', encoding='utf-8') as out_f:
        for file_name, line_count, lines in files_data:
            out_f.write(file_name + '\n')
            out_f.write(str(line_count) + '\n')
            out_f.writelines(lines)

if __name__ == "__main__":
    input_file_names = ["1.txt", "2.txt", "3.txt"]  # замените на свои файлы
    merge_files_sorted("result.txt", input_file_names)
    print("Файлы успешно объединены в result.txt")