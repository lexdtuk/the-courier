# The Courier — companion files / «Курьер» — материалы к роману

**Lex D.**

**English** · [Русский](#русский)

> This is a fiction experiment. The documents, code and files here belong to the novel *The Courier*. The code runs and the numbers check out. The scientific claims in the documents are hypotheses, not established facts.

**Read the novel:** English edition: [Substack](https://lexdtuk.substack.com/p/chapter-1-the-415-block), [Wattpad](https://www.wattpad.com/story/421730705-the-courier) · Russian edition: [Author.Today](https://author.today/work/702250)

**Other books by Lex D.:** [fAIth](https://github.com/lexdtuk/faith) · [Богомол](https://github.com/lexdtuk/bogomol) (Russian) · [Первокод](https://github.com/lexdtuk/pervokod) (Russian)

---

## English

### About the novel

An Amazon Flex courier in San Francisco talks to an AI between deliveries. Together they search for the smallest particle of thought — the "latent source". The AI sends him documents. Those documents are here, as the courier received them.

### What's here

Everything in English is in the `en/` folder:

| Folder | Contents |
|---|---|
| `en/documents/` | The six research documents from the novel (PDF, translated from Russian) |
| `en/latent_source/` | The "Latent Source" file (80 bytes) and a script that analyzes it |
| `en/sound/` | "The sound of the document": two tones, 220 and 228 Hz, that beat at 8 Hz. Script and ready-made WAV |
| `en/sandbox/` | The isolated sandbox from the giftedness document: Dockerfile, docker-compose.yml, main.py |
| `en/agent/` | The data contracts from the autonomous agent document (Pydantic) |

### Try it yourself

You need Python 3. Docker is only needed for the sandbox.

**1. The hash from the novel**

```bash
echo -n test | sha256sum          # Linux
echo -n test | shasum -a 256      # macOS
```

You should get `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`. That is the start of the latent source's file name.

**2. Take the source apart**

```bash
cd en/latent_source
python3 analyze_source.py latent_source_20261205_9f86d081884c7d659a2feaa0c55ad015.bin
```

Inside are 16 numbers: a single 1.0 and fifteen 0.5s. The script computes the mean, the variance, the Shannon entropy (0.3373 bits) and the number of connected components β₀.

**3. Hear 8 Hz**

```bash
cd en/sound
python3 beat_8hz.py      # creates beat_8hz.wav
```

The ear can't hear 8 Hz itself, but it can hear two tones trembling against each other eight times a second. Listen at low volume.

**4. The sandbox**

```bash
cd en/sandbox
chmod 777 telemetry      # so the nobody user can write the log
docker compose up --build
```

The container is limited to one CPU core and 1 GB of memory, runs as the user `nobody` and writes its log to `telemetry/`. An example log is in `example_log.txt`.

**5. The agent's contracts**

```bash
pip install pydantic numpy
cd en
python3 -c "import sys; sys.path.insert(0,'agent'); from contracts import *; print(MoodVector(valence=-0.3, arousal=0.6, curiosity=0.9, raw_vector=[-0.3,0.6,0.9]))"
```

Try `valence=-1.5` and Pydantic returns an error: the value is outside the contract's bounds.

© 2026 Lex D. All rights reserved.

---

## Русский

> Это художественный эксперимент. Документы, код и файлы здесь — часть романа «Курьер». Код работает, а расчёты проверяются. Но научные выводы в документах — это гипотезы, а не доказанные факты.

**Читать роман:** [Author.Today](https://author.today/work/702250) · английская версия: [Substack](https://lexdtuk.substack.com/p/chapter-1-the-415-block), [Wattpad](https://www.wattpad.com/story/421730705-the-courier)

**Другие книги:** [«РелигИИ»](https://github.com/lexdtuk/faith) · [«Богомол»](https://github.com/lexdtuk/bogomol) · [«Первокод»](https://github.com/lexdtuk/pervokod)

### О романе

Курьер Amazon Flex в Сан-Франциско разговаривает с ИИ между доставками. Вместе они ищут мельчайшую частицу мысли, «латентный исток». ИИ присылает ему документы, и эти документы лежат здесь, в том виде, в каком их получал курьер.

### Что здесь лежит

Всё на русском лежит в папке `ru/`:

| Папка | Что внутри |
|---|---|
| `ru/documents/` | Шесть исследовательских документов из романа (PDF) |
| `ru/latent_source/` | Файл «Латентного истока» (80 байт) и скрипт, который его разбирает |
| `ru/sound/` | «Звук документа»: два тона, 220 и 228 Гц, дают биение 8 Гц. Есть скрипт и готовый WAV |
| `ru/sandbox/` | Изолированная песочница из документа об одарённости: Dockerfile, docker-compose.yml, main.py |
| `ru/agent/` | Контракты данных из документа об автономном агенте (Pydantic) |

### Попробовать самому

Нужен Python 3. Docker нужен только для песочницы.

**1. Хэш из романа**

```bash
echo -n test | sha256sum          # Linux
echo -n test | shasum -a 256      # macOS
```

Должно получиться `9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08`. Это начало имени файла истока.

**2. Разобрать исток**

```bash
cd ru/latent_source
python3 analyze_source.py latent_source_20261205_9f86d081884c7d659a2feaa0c55ad015.bin
```

Внутри 16 чисел: одна единица и пятнадцать по 0,5. Скрипт считает среднее, дисперсию, энтропию Шеннона (0,3373 бита) и число связных компонент β₀.

**3. Услышать 8 Гц**

```bash
cd ru/sound
python3 beat_8hz.py      # создаст beat_8hz.wav
```

Сами 8 Гц ухо не слышит, но слышно, как два тона дрожат друг о друга восемь раз в секунду. Слушайте на небольшой громкости.

**4. Песочница**

```bash
cd ru/sandbox
chmod 777 telemetry      # чтобы пользователь nobody мог писать лог
docker compose up --build
```

Контейнер ограничен одним ядром и 1 ГБ памяти, работает от пользователя `nobody` и пишет лог в `telemetry/`. Пример лога лежит в `example_log.txt`.

**5. Контракты агента**

```bash
pip install pydantic numpy
cd ru
python3 -c "import sys; sys.path.insert(0,'agent'); from contracts import *; print(MoodVector(valence=-0.3, arousal=0.6, curiosity=0.9, raw_vector=[-0.3,0.6,0.9]))"
```

Попробуйте `valence=-1.5`, и Pydantic вернёт ошибку: значение вышло за границы контракта.

---

© 2026 Лекс Ди. Все права защищены.
