# Отчет по ДЗ 5

Я нарешал на 10

## 4. Готовый инструмент на localhost

initialize: моя команда и ответ

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "initialize",
    "params": {
        "protocolVersion": "2025-11-25",
        "capabilities": {},
        "clientInfo": {
            "name": "shwec",
            "version": "1.0"
        }
    }
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:21:09 GMT
server: uvicorn
content-type: application/json
content-length: 275

{"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
```

notifications/initialized: моя команда и HTTP-статус

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "method": "notifications/initialized"
}'
```

```text
HTTP/1.1 202 Accepted
date: Sun, 20 Dec 2026 15:28:02 GMT
server: uvicorn
content-type: application/json
content-length: 0
```

tools/list: моя команда и ответ

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:30:08 GMT
server: uvicorn
content-type: application/json
content-length: 334

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}}]}}
```

tools/call: моя команда и ответ

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "ping",
        "arguments": {}
    }
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:32:04 GMT
server: uvicorn
content-type: application/json
content-length: 131

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}
```

На что я посмотрел в inputSchema, чтобы выбрать аргументы:

у ping в inputSchema поле properties пустое и нет обязательных аргументов, поэтому в arguments я передал {}

## 6. Поиск аудитории на localhost

Вывод тестов:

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

Список инструментов после регистрации поиска:

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:40:13 GMT
server: uvicorn
content-type: application/json
content-length: 767

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

Мои вызовы для orbit и ORBIT и оба результата:

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "lookup_club_room",
        "arguments": {
            "club_id": "orbit"
        }
    }
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:41:55 GMT
server: uvicorn
content-type: application/json
content-length: 135

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 4,
    "method": "tools/call",
    "params": {
        "name": "lookup_club_room",
        "arguments": {
            "club_id": "ORBIT"
        }
    }
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:42:56 GMT
server: uvicorn
content-type: application/json
content-length: 175

{"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
```

для orbit получил Б-204, а для ORBIT «Клуб не найден», тк регистр учитывается. в обоих случаях isError равен false

## 8. Контейнер на ВМ

запускал контейнер у себя на маке через Docker Desktop. обе команды выполнял из папки starter

Мои команды сборки и запуска:

```bash
docker build -t hw5-mcp .
docker run -d --name hw5-mcp -p 127.0.0.1:8000:8000 hw5-mcp
```

```text
0e8f38cdf1f01e019c05cc26ece6e3f5ed77c0ec00945dd0f60efc3b1446e9c3
```

вывод docker ps, список инструментов и вызов поиска из того же терминала

```bash
docker ps
```

```text
CONTAINER ID   IMAGE     COMMAND                  CREATED          STATUS         PORTS                      NAMES
0e8f38cdf1f0   hw5-mcp   "python server.py --…"   10 seconds ago   Up 9 seconds   127.0.0.1:8000->8000/tcp   hw5-mcp
```

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 2,
    "method": "tools/list"
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:55:34 GMT
server: uvicorn
content-type: application/json
content-length: 767

{"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
```

```bash
curl -i http://127.0.0.1:8000/mcp \
-H 'Content-Type: application/json' \
-H 'Accept: application/json, text/event-stream' \
-H 'MCP-Protocol-Version: 2025-11-25' \
-d '{
    "jsonrpc": "2.0",
    "id": 3,
    "method": "tools/call",
    "params": {
        "name": "lookup_club_room",
        "arguments": {
            "club_id": "orbit"
        }
    }
}'
```

```text
HTTP/1.1 200 OK
date: Sun, 20 Dec 2026 15:57:01 GMT
server: uvicorn
content-type: application/json
content-length: 135

{"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
```

## 10. Вопрос ассистенту

использовал Codex CLI. подключил его к серверу в контейнере по адресу http://127.0.0.1:8000/mcp

сначала codex выбрал нужную функцию, но не смог запросить подтверждение в режиме exec. поэтому на один запуск разрешил ему вызывать эту функцию без подтверждения

```bash
/Applications/ChatGPT.app/Contents/Resources/codex-cli/bin/codex exec \
--json \
--ephemeral \
--disable apps \
--sandbox read-only \
-c 'mcp_servers.clubs.url="http://127.0.0.1:8000/mcp"' \
-c 'mcp_servers.clubs.tools.lookup_club_room.approval_mode="approve"' \
'в какой аудитории собирается клуб orbit?'
```

мой вопрос

в какой аудитории собирается клуб orbit?

вызов и ответ из лога codex

```jsonl
{"type":"item.started","item":{"id":"item_3","type":"mcp_tool_call","server":"clubs","tool":"lookup_club_room","arguments":{"club_id":"orbit"},"result":null,"error":null,"status":"in_progress"}}
{"type":"item.completed","item":{"id":"item_3","type":"mcp_tool_call","server":"clubs","tool":"lookup_club_room","arguments":{"club_id":"orbit"},"result":{"content":[{"type":"text","text":"Б-204"}],"structured_content":{"result":"Б-204"}},"error":null,"status":"completed"}}
{"type":"item.completed","item":{"id":"item_4","type":"agent_message","text":"Клуб Orbit собирается в аудитории **Б-204**.","phase":"final_answer"}}
```

ответ

Клуб Orbit собирается в аудитории Б-204.
