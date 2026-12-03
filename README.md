# Back Cluster

Backend desenvolvido em Python com Flask, utilizando Docker Compose para executar e integrar os serviços.

## Tecnologias utilizadas

- Python
- Flask
- PostgreSQL
- RabbitMQ
- Redis
- Docker
- Docker Compose

## Arquitetura

O projeto utiliza os seguintes serviços:

- **Flask:** disponibiliza a API REST.
- **RabbitMQ:** gerencia a fila de tarefas.
- **Worker:** consome e processa as tarefas recebidas.
- **PostgreSQL:** armazena as tarefas processadas.
- **Redis:** armazena resultados em cache.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd back-cluster
```

### 2. Configurar as variáveis de ambiente

Crie seu arquivo `.env` a partir do modelo:

```bash
cp .env.example .env
```

Edite o arquivo `.env` e configure suas senhas.

### 3. Iniciar os containers

```bash
docker compose up -d --build
```

### 4. Verificar os containers

```bash
docker compose ps
```

## Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/health` | Verifica se a API está funcionando |
| POST | `/tasks` | Envia uma tarefa para processamento |
| GET | `/tasks` | Lista as tarefas cadastradas |

## Exemplo de requisição

Enviar uma tarefa:

```bash
curl -X POST http://localhost:5000/tasks \
-H "Content-Type: application/json" \
-d '{"number": 70}'
```

Consultar tarefas:

```bash
curl http://localhost:5000/tasks
```

Verificar a API:

```bash
curl http://localhost:5000/health
```

## Acessos locais

- API: http://localhost:5000
- RabbitMQ Management: http://localhost:15672
- PostgreSQL: localhost:5433
- Redis: localhost:6379

## Encerrar os containers

```bash
docker compose down
```

Os dados do PostgreSQL são mantidos no volume Docker ao encerrar os containers com esse comando.
