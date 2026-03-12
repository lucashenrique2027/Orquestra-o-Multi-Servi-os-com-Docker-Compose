# API Documentation

## Endpoints

### GET /api/posts
Retorna uma lista de todos os posts.

**Resposta:**
```json
[
  {
    "id": 1,
    "title": "Título do Post",
    "content": "Conteúdo do post...",
    "created_at": "2023-01-01T00:00:00"
  }
]
```

### POST /api/posts
Cria um novo post.

**Corpo da requisição:**
```json
{
  "title": "Título do Post",
  "content": "Conteúdo do post"
}
```

### GET /api/posts/:id
Retorna um post específico.

### PUT /api/posts/:id
Atualiza um post existente.

### DELETE /api/posts/:id
Deleta um post.