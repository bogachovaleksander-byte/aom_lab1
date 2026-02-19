"""
Формат файлу input.txt:
# Лінійна частина
a=2.5
c=3.1

# Циклічна частина
f=1.2
a_list=1 2 3 4 5 6 7 8 9 10 11
c_list=1 2 3 4 5 6 7 8 9 10 11
g_list=1 2 3 4 5 6 7 8 9 10 11
"""
import os
def load_from_file(path: str) -> dict:
    """Читає параметри з текстового файлу. Повертає словник ключ→значення."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Файл не знайдено: {path}")

    data = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, _, value = line.partition("=")
                data[key.strip()] = value.strip()
    return data

def save_result(path: str, content: str) -> None:
    """Зберігає результат у текстовий файл."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def get_sample_input_content() -> str:
    return (
        "# Лінійна частина (Y1)\n"
        "a=2.5\n"
        "c=3.1\n\n"
        "# Циклічна частина (f)\n"
        "f=1.2\n"
        "a_list=1 2 3 4 5 6 7 8 9 10 11\n"
        "c_list=0.1 0.2 0.3 0.4 0.5 0.6 0.7 0.8 0.9 1.0 1.1\n"
        "g_list=2 2 2 2 2 2 2 2 2 2 2\n"
    )
