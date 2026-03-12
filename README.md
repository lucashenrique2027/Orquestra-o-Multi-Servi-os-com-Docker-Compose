# TF03 - Sistema de Blog Multi-Container

## Aluno

- **Nome:** Lucas
- **RA:** [Seu RA:6324537]
- **Curso:** Análise e Desenvolvimento de Sistemas

## Objetivo

Demonstrar domínio de orquestração de múltiplos serviços usando Docker Compose, implementando comunicação inter-container e persistência de dados.

## Arquitetura

- **Nginx Proxy:** Load balancer e proxy reverso (porta 80)
- **Frontend:** Interface web em HTML/CSS/JavaScript (porta 3000 interna)
- **Backend:** API REST em Python/Flask (porta 5000 interna)
- **Database:** MySQL 8.0 com persistência

### Serviços

| Serviço | Imagem | Porta Interna | Rede |
|---------|--------|---------------|------|
| nginx-proxy | nginx:alpine | 80 | blog-network |
| frontend | ./frontend | 3000 | blog-network |
| backend | ./backend | 5000 | blog-network |
| database | mysql:8.0 | 3306 | blog-network |

## Como Executar

### Pré-requisitos

- Docker instalado
- Docker Compose instalado

### Execução

```bash
# Clone o repositório
git clone [URL_DO_SEU_REPO]
cd TF03

# Subir todos os serviços
docker-compose up -d --build

# Verificar status
docker-compose ps

# Acessar aplicação
# Frontend: http://localhost
# API: http://localhost/api/posts
```

### Comandos Úteis

```bash
# Ver logs de todos os serviços
docker-compose logs -f

# Ver logs de serviço específico
docker-compose logs -f backend

# Parar todos os serviços
docker-compose down

# Parar e remover volumes
docker-compose down -v
```

## Funcionalidades

✅ Listar posts existentes
✅ Visualizar post individual
✅ Criar novo post
✅ Editar post existente
✅ Deletar post

## Endpoints da API

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | /health | Verifica saúde da API |
| GET | /api/posts | Lista todos os posts |
| GET | /api/posts/:id | Obtém post específico |
| POST | /api/posts | Cria novo post |
| PUT | /api/posts/:id | Atualiza post |
| DELETE | /api/posts/:id | Remove post |

### Exemplos de Requisições

**Listar posts:**
```bash
curl http://localhost/api/posts
```

**Criar post:**
```bash
curl -X POST http://localhost/api/posts \
  -H "Content-Type: application/json" \
  -d '{"title": "Meu Post", "content": "Conteúdo do post"}'
```

**Obter post específico:**
```bash
curl http://localhost/api/posts/1
```

**Atualizar post:**
```bash
curl -X PUT http://localhost/api/posts/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "Post Atualizado", "content": "Novo conteúdo"}'
```

**Deletar post:**
```bash
curl -X DELETE http://localhost/api/posts/1
```

## Persistência

- **Dados do banco:** Volume `blog-data` (/var/lib/mysql)
- **Logs do Nginx:** Volume `nginx-logs` (/var/log/nginx)
- Dados sobrevivem a restart dos containers compartilhados

## Configuração de Healthchecks

Todos os serviços possuem healthchecks configurados:

- **Nginx:** Verifica acesso via HTTP
- **Frontend:** Verifica disponibilidade da porta 3000
- **Backend:** Verifica endpoint /health
- **Database:** Verifica ping do MySQL

## Comunicação Inter-Container

- Frontend acessa Backend via http://backend:5000
- Backend conecta ao banco via host `database` e porta 3306
- Nginx faz proxy reverso para ambos via rede `blog-network`

## Estrutura de Diretórios

```
TF03/
├── README.md
├── docker-compose.yml
├── nginx/
│   ├── Dockerfile
│   └── nginx.conf
├── frontend/
│   ├── Dockerfile
│   ├── index.html
│   ├── post.html
│   ├── novo-post.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   ├── requirements.txt
│   └── models/
├── database/
│   ├── init.sql
│   └── schema.sql
└── docs/
    ├── api.md
    └── architecture.md
```

## Testes

```bash
# Teste completo
docker-compose up -d --build

# Verificar status dos serviços
docker-compose ps

# Testar healthchecks
docker-compose ps

# Testar API
curl http://localhost/api/posts

# Parar tudo
docker-compose down
```

## Dicas

- Teste comunicação entre containers: `docker-compose exec backend ping database`
- Verifique logs em tempo real: `docker-compose logs -f`
- Valide persistência: Crie posts, execute `docker-compose down` e levante novamente
- Use `docker-compose ps` para verificar status dos healthchecks

## Repositório GitHub

- **Nome:** `tfsImplantacaoSistemas2026`
- **Pasta:** `TF03/`
- **Visibilidade:** Público# tfsImplantacaoSistemas2026
