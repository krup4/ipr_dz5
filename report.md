# Отчет

## 4. Готовый инструмент на localhost

### 1. `initialize`

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  --json '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"curl","version":"1.0"}}}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 1,
    "result": {
        "capabilities": {
            "prompts": { "listChanged": false },
            "resources": { "listChanged": false, "subscribe": false },
            "tools": { "listChanged": false }
        },
        "protocolVersion": "2025-11-25",
        "serverInfo": { "name": "Клубное расписание", "version": "0.1.0" }
    }
}
```

Сервер подтвердил версию протокола `2025-11-25`. В следующих запросах она передаётся в заголовке `MCP-Protocol-Version`.

### 2. `notifications/initialized`

Запрос:

```bash
curl -i http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","method":"notifications/initialized"}'
```

Ответ:

```http
HTTP/1.1 202 Accepted
date: Sat, 19 Dec 2026 11:29:17 GMT
server: uvicorn
content-type: application/json
content-length: 0
```

Запрос отправлен без `id`. Ответ получен с `202 Accepted` и пустым телом.

### 3. `tools/list`

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 2,
    "result": {
        "tools": [
            {
                "description": "Проверить связь с сервером",
                "inputSchema": {
                    "properties": {},
                    "type": "object",
                    "title": "pingArguments"
                },
                "name": "ping",
                "outputSchema": {
                    "properties": {
                        "result": { "title": "Result", "type": "string" }
                    },
                    "required": ["result"],
                    "type": "object",
                    "title": "pingOutput"
                }
            }
        ]
    }
}
```

В `inputSchema` инструмента `ping` указан тип `object`, список свойств пуст (`"properties":{}`), а поле `required` отсутствует. Поэтому будем передавать пустой объект `"arguments":{}`.

### 4. `tools/call`

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ping","arguments":{}}}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 3,
    "result": {
        "content": [{ "text": "pong", "type": "text" }],
        "isError": false,
        "structuredContent": { "result": "pong" }
    }
}
```

Все отработало верно, получено `{"result":"pong"}`.

## 6. Поиск аудитории на localhost

### Тесты

Из каталога `starter`:

```bash
.venv/bin/python -m unittest discover -s tests -v
```

```text
test_all_clubs (test_lookup.LookupTests.test_all_clubs) ... ok
test_lookup_is_case_sensitive (test_lookup.LookupTests.test_lookup_is_case_sensitive) ... ok
test_unknown_club (test_lookup.LookupTests.test_unknown_club) ... ok
test_ping (test_ping.PingTests.test_ping) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.000s

OK
```

### Начальные запросы

После `initialize` и `notifications/initialized` из раздела на 4 балла:

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 2,
    "result": {
        "tools": [
            {
                "description": "Проверить связь с сервером",
                "inputSchema": {
                    "properties": {},
                    "type": "object",
                    "title": "pingArguments"
                },
                "name": "ping",
                "outputSchema": {
                    "properties": {
                        "result": { "title": "Result", "type": "string" }
                    },
                    "required": ["result"],
                    "type": "object",
                    "title": "pingOutput"
                }
            },
            {
                "description": "Найти аудиторию клуба по точному идентификатору",
                "inputSchema": {
                    "properties": {
                        "club_id": { "title": "Club Id", "type": "string" }
                    },
                    "required": ["club_id"],
                    "type": "object",
                    "title": "lookup_club_roomArguments"
                },
                "name": "lookup_club_room",
                "outputSchema": {
                    "properties": {
                        "result": { "title": "Result", "type": "string" }
                    },
                    "required": ["result"],
                    "type": "object",
                    "title": "lookup_club_roomOutput"
                }
            }
        ]
    }
}
```

Появился `lookup_club_room` с соответствующей схемой.

### Вызов с `orbit`

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 3,
    "result": {
        "content": [{ "text": "Б-204", "type": "text" }],
        "isError": false,
        "structuredContent": { "result": "Б-204" }
    }
}
```

### Вызов с `ORBIT`

Запрос:

```bash
curl http://127.0.0.1:8000/mcp \
  -H 'Accept: application/json, text/event-stream' \
  -H 'MCP-Protocol-Version: 2025-11-25' \
  --json '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
```

Ответ:

```json
{
    "jsonrpc": "2.0",
    "id": 4,
    "result": {
        "content": [{ "text": "Клуб не найден", "type": "text" }],
        "isError": false,
        "structuredContent": { "result": "Клуб не найден" }
    }
}
```

Для `orbit` сервер вернул `Б-204`, для `ORBIT` — `Клуб не найден`. Оба вызова завершились с `isError: false`.

## 8. Контейнер на ВМ

- Мои команды сборки и запуска:
- Вывод одного сеанса на ВМ: `docker ps`, список инструментов и вызов поиска с результатом:

## 10. Вопрос ассистенту

- Название клиента и способ подключения к серверу на ВМ (без секретов):
- Запись диалога или скриншоты: вопрос, имя вызванного инструмента, аргументы, результат, итоговый ответ:
-
