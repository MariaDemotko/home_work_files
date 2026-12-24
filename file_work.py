# -*- coding: utf-8 -*-
"""
Парсер телеметрии умного дома.
Читает iot_raw.txt, валидирует строки, корректные данные
записывает в iot_clean.txt, ошибки и статистику — в iot_log.txt.
"""

INPUT_FILE = "iot_raw.txt"
CLEAN_FILE = "iot_clean.txt"
LOG_FILE = "iot_log.txt"

TEMP_RANGE = (-50.0, 50.0)
HUM_RANGE = (0.0, 100.0)
TIMESTAMP_LENGTH = 19


def create_input_file(path):
    """Создаёт входной файл с примером данных из задания, если его ещё нет."""
    sample = (
        "2023-10-25 10:00:00 S1 22.5 45.0\n"
        "2023-10-25 10:00:05 S2 150.0 30.0\n"
        "2023-10-25 S3 20.0 50.0\n"
        "2023-10-25 10:00:10 S4 21.0 abc\n"
    )
    with open(path, "w", encoding="utf-8") as file:
        file.write(sample)


def parse_line(line):
    """Валидирует одну строку телеметрии.

    Бросает IndexError / ValueError с понятным описанием проблемы.
    Возвращает кортеж полей (timestamp, sensor_id, temp_str, hum_str).
    """
    # Timestamp содержит пробел (YYYY-MM-DD HH:MM:SS), поэтому разбираем
    # строку справа налево: последние 3 поля — SensorID, Temp, Humidity,
    # всё, что осталось, — это Timestamp.
    fields = line.rsplit(" ", 3)

    # 1. Ровно 4 поля: Timestamp, SensorID, Temperature, Humidity
    if len(fields) != 4:
        raise IndexError(f"ожидалось 4 поля, получено {len(fields)}")

    timestamp, sensor_id, temp_str, hum_str = fields

    # 2. Timestamp — строка длиной ровно 19 символов (YYYY-MM-DD HH:MM:SS)
    if len(timestamp) != TIMESTAMP_LENGTH:
        raise ValueError("Invalid timestamp length")

    # 3. Числовые поля: float() сам бросает ValueError с текстом
    #    "could not convert string to float: ..."
    temperature = float(temp_str)
    humidity = float(hum_str)

    # 4. Диапазоны значений
    if not (TEMP_RANGE[0] <= temperature <= TEMP_RANGE[1]):
        raise ValueError(
            f"Temperature {temp_str} out of bounds "
            f"[{TEMP_RANGE[0]}, {TEMP_RANGE[1]}]"
        )
    if not (HUM_RANGE[0] <= humidity <= HUM_RANGE[1]):
        raise ValueError(
            f"Humidity {hum_str} out of bounds "
            f"[{HUM_RANGE[0]}, {HUM_RANGE[1]}]"
        )

    return timestamp, sensor_id, temp_str, hum_str


def format_record(record):
    """Готовит строку для clean-файла: поля через разделитель *."""
    timestamp, sensor_id, temp_str, hum_str = record
    return f"{timestamp} * {sensor_id} {temp_str} * {hum_str}"


def append_log(log_path, entries):
    """Дописывает сообщения в лог-файл. Сбой логирования не роняет программу."""
    try:
        with open(log_path, "a", encoding="utf-8") as log_file:
            for entry in entries:
                log_file.write(entry + "\n")
    except OSError as exc:
        print(f"Не удалось записать лог: {exc}")


def process_file(input_path=INPUT_FILE, clean_path=CLEAN_FILE, log_path=LOG_FILE):
    """Главная обработка: чтение, валидация, разделение данных, отчёт."""
    total = 0            # всего строк с данными
    ok = 0               # прошли все проверки
    errors = 0           # отбракованы
    valid_records = []   # корректные записи до записи в clean-файл
    log_entries = []     # сообщения об ошибках до записи в лог

    try:
        # --- try: чтение и валидация ---
        with open(input_path, encoding="utf-8") as raw_file:
            print(f"Читаю файл {input_path}...")

            # построчное чтение: не грузим весь файл в память
            for line_number, raw_line in enumerate(raw_file, start=1):
                total += 1
                line = raw_line.strip()

                try:
                    record = parse_line(line)
                except (ValueError, IndexError) as exc:
                    # --- except: битая строка пропускается, ошибка в лог ---
                    errors += 1
                    log_entries.append(f"[ОШИБКА] Строка {line_number}: {exc}")
                    print(f"Строка {line_number}: пропущена — {exc}")
                else:
                    ok += 1
                    valid_records.append(format_record(record))

    except FileNotFoundError:
        log_entries.append(f"[КРИТИЧЕСКАЯ ОШИБКА] Входной файл {input_path} не найден")
        print(f"Ошибка: входной файл {input_path} не найден.")
    except UnicodeDecodeError as exc:
        log_entries.append(f"[КРИТИЧЕСКАЯ ОШИБКА] Неверная кодировка файла: {exc}")
        print(f"Ошибка: не удалось прочитать {input_path} в кодировке UTF-8.")
    except OSError as exc:
        log_entries.append(f"[КРИТИЧЕСКАЯ ОШИБКА] Ошибка доступа к файлу: {exc}")
        print(f"Ошибка при работе с файлом: {exc}")

    else:
        # --- else: выполняется, только если файл успешно открыт и обработан ---
        with open(clean_path, "w", encoding="utf-8") as clean_file:
            for clean_line in valid_records:
                clean_file.write(clean_line + "\n")
        print(f"Валидные данные записаны в {clean_path} ({len(valid_records)} шт.).")

    finally:
        # --- finally: статистика пишется всегда, даже при критической ошибке ---
        stats_line = f"[СТАТИСТИКА] Обработано: {total}, Успешно: {ok}, Ошибок: {errors}"
        log_entries.append(stats_line)
        append_log(log_path, log_entries)
        print(stats_line)
        print(f"Отчёт сохранён в {log_path}.")


def main():
    print("=== Парсер телеметрии умного дома ===")
    create_input_file(INPUT_FILE)
    process_file()
    print("=== Работа завершена ===")


if __name__ == "__main__":
    main()
