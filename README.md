# Учебная виртуальная машина — вариант 18

Проект реализуется по пяти этапам практической работы № 3. Язык реализации — Python 3.10+; используются только модули стандартной библиотеки.

## Этап 1. CSV и промежуточное представление

Ассемблер принимает CSV-файл, разбирает команды и формирует человекочитаемое промежуточное представление. Запуск тестов — `run.bat` в Windows или `sh run.sh` в Linux/macOS.

## Этап 2. Формирование машинного кода

Команды упаковываются в little-endian последовательность байтов. Команда `LOAD_CONST` занимает 4 байта, `READ` — 3, `WRITE` — 4, `NEG` — 2. Ассемблер сохраняет результат в файл `--output`, выводит количество команд и размер файла.

Проверка эталонных байтов: `python -m uvm18.assembler -i examples/specification.csv -o build/spec.bin --test`.

## Этап 3. Интерпретатор и операции с памятью

Интерпретатор загружает байты программы в общую адресуемую память, декодирует команды по PC и использует восемь регистров. Память команд и данных общая; регистры являются отдельным регистровым файлом. Реализованы `LOAD_CONST`, `READ` и `WRITE`. Дамп диапазона памяти сохраняется в CSV.

Пример копирования массива: `examples/copy_array.csv`. Сборка и запуск:

```powershell
$env:PYTHONPATH = "src"
python -m uvm18.assembler -i examples/copy_array.csv -o build/copy.bin
python -m uvm18.interpreter -i build/copy.bin -d build/copy-memory.csv --start 512 --end 522
```

## Этап 4. Арифметико-логическое устройство

Добавлена команда `NEG,B,C`: регистр `B` получает противоположное значение регистра `C`. Команда занимает 2 байта. Проверочный пример находится в `examples/negation_demo.csv`.

```powershell
$env:PYTHONPATH = "src"
python -m uvm18.assembler -i examples/negation_demo.csv -o build/neg.bin
python -m uvm18.interpreter -i build/neg.bin -d build/neg-memory.csv --start 700 --end 700
```
