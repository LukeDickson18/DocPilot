# Docker Commands

## Docker Compose

Start the application:
```bash
docker compose up
```

Start and rebuild images:
```bash
docker compose up --build
```

Start with file watching enabled:
```bash
docker compose up --watch
```

Stop and remove containers:
```bash
docker compose down
```

Stop and remove orphaned containers:
```bash
docker compose down --remove-orphans
```

View backend logs:
```bash
docker compose logs backend
```

View backend logs (follow output):
```bash
docker compose logs -f backend
```

Remove volumes when shutting down:
```bash
docker compose down -v
```

---

## Docker Containers

List running containers:
```bash
docker ps
```

Open a shell inside a running container:
```bash
docker exec -it <container_name> bash
```

---

## Docker Model Runner

Pull a model:
```bash
docker model pull ai/gemma3
```

### Test from the Host (Windows CMD)

```bash
curl -X POST "http://localhost:12434/engines/v1/chat/completions" ^
  -H "Content-Type: application/json" ^
  -d "{\"model\":\"ai/gemma3\",\"messages\":[{\"role\":\"system\",\"content\":\"You are a helpful assistant.\"},{\"role\":\"user\",\"content\":\"Please write 500 words about birding in Southern Africa\"}]}"
```

> **Note:** The `^` line continuation works in **Windows Command Prompt (CMD)**. If you're using **PowerShell**, place the command on a single line or use PowerShell's backtick (`` ` ``) for line continuation.

### Test from Inside a Docker Container

```bash
curl http://model-runner.docker.internal/engines/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ai/gemma3",
    "messages": [
      {
        "role": "system",
        "content": "You are a helpful assistant."
      },
      {
        "role": "user",
        "content": "Please write 500 words about birding in Southern Africa"
      }
    ]
  }'
```