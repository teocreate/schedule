# Расписание ФМК/БО263-3/1 — 5 семестр 2026/27

Расписание занятий СПбГИК в формате iCalendar. Один файл — [`schedule.ics`](schedule.ics),
220 занятий с 2 сентября по 23 декабря 2026, время московское (Europe/Moscow).

## Подписаться

**Ссылка для подписки:**

```
https://raw.githubusercontent.com/teocreate/schedule/HEAD/schedule.ics
```

**Диплинк** — открывает системный календарь с диалогом подписки (iPhone, iPad, Mac,
Outlook, Android с приложением календаря):

```
webcal://raw.githubusercontent.com/teocreate/schedule/HEAD/schedule.ics
```

<a href="webcal://raw.githubusercontent.com/teocreate/schedule/HEAD/schedule.ics">→ Добавить в календарь</a>

**Google Календарь** — [добавить одним кликом](https://calendar.google.com/calendar/r?cid=webcal%3A%2F%2Fraw.githubusercontent.com%2Fteocreate%2Fschedule%2FHEAD%2Fschedule.ics)

**Outlook в браузере** — [добавить одним кликом](https://outlook.live.com/calendar/0/addfromweb?url=https%3A%2F%2Fraw.githubusercontent.com%2Fteocreate%2Fschedule%2FHEAD%2Fschedule.ics&name=%D0%A4%D0%9C%D0%9A%2F%D0%91%D0%9E263-3%2F1)

### Вручную

| Клиент | Куда идти |
| --- | --- |
| iPhone / iPad | Настройки → Календарь → Учётные записи → Другое → Подписной календарь → вставить ссылку |
| macOS Календарь | Файл → Новая подписка на календарь → вставить ссылку |
| Google Календарь | Другие календари → **+** → Подписаться по URL |
| Яндекс Календарь | Настройки → Подписки на календари → добавить по ссылке |
| Outlook | Добавить календарь → Подписаться из Интернета |

## Подписка ≠ импорт

Ссылка выше — это **подписка**: календарь периодически сам скачивает файл заново.
Правки в этом репозитории доедут до всех, кто подписан, без каких-либо действий с их стороны.

А вот скачанный `.ics`-файл, импортированный кнопкой «Импорт», — **разовый снимок**.
Такие события живут в календаре сами по себе и уже никогда не обновятся.

Как быстро приезжают изменения:

| Клиент | Частота обновления |
| --- | --- |
| Apple (iOS / macOS) | настраивается при подписке: от 5 минут до недели |
| Google Календарь | принудительно раз в 8–24 часа, вручную не ускорить |
| Яндекс, Outlook, Thunderbird | обычно несколько часов |

В файл прописаны `REFRESH-INTERVAL` и `X-PUBLISHED-TTL` на 6 часов — клиенты, которые
это читают, будут опрашивать ссылку чаще. Google подсказку игнорирует. `raw.githubusercontent.com`
кэширует ответ примерно на 5 минут, так что задержка на стороне GitHub несущественна.

Практический вывод: срочную замену пары (перенос на сегодня) через подписку доносить
не стоит — Google-подписчики узнают о ней с опозданием до суток. Про такое лучше писать
в чат, а календарь править для порядка.

## Как вносить изменения

1. Правим `schedule.ics` — прямо в веб-интерфейсе GitHub или локально.
2. **Не меняем `UID` у существующих занятий.** По UID клиенты понимают, что это то же
   самое событие: поменяли время — событие переедет; поменяли UID — получится дубль.
3. Коммитим и пушим. Всё, у подписчиков обновится само.

Отмена пары: удалить блок `BEGIN:VEVENT … END:VEVENT` целиком.
Перенос: поправить `DTSTART` / `DTEND`, `UID` оставить как есть.

Формат требует переводов строк `CRLF` и строк не длиннее 75 байт — длинные значения
переносятся на следующую строку с пробелом в начале. Перед коммитом можно проверить:

```
python3 tools/validate_ics.py schedule.ics
```

Это же делает GitHub Actions на каждый пуш ([`.github/workflows/validate.yml`](.github/workflows/validate.yml)).

## Красивая ссылка через GitHub Pages

В репозитории лежит страница [`index.html`](index.html) с кнопками подписки и воркфлоу
[`.github/workflows/pages.yml`](.github/workflows/pages.yml). Включить: **Settings → Pages →
Source: GitHub Actions**. После этого появятся адреса покороче:

- страница — `https://teocreate.github.io/schedule/`
- подписка — `https://teocreate.github.io/schedule/schedule.ics`
- диплинк — `webcal://teocreate.github.io/schedule/schedule.ics`

Ссылки на `raw.githubusercontent.com` работают и без Pages, они полностью равноценны.
