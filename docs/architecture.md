# Arquitetura do Sistema TF4

## Visão Geral

O TF4 é uma aplicação web full-stack containerizada composta por:

- **Frontend**: Interface do usuário em HTML/CSS/JavaScript puro
- **Backend**: API REST em Python usando Flask
- **Banco de Dados**: PostgreSQL
- **Servidor Web**: Nginx como proxy reverso
- **Containerização**: Docker e Docker Compose

## Componentes

### Frontend
- Tecnologias: HTML5, CSS3, JavaScript (ES6+)
- Responsável pela interface do usuário
- Consome a API REST do backend

### Backend
- Framework: Flask (Python)
- Fornece API RESTful
- Gerencia a lógica de negócio
- Conecta com o banco de dados PostgreSQL

### Banco de Dados
- PostgreSQL 13
- Armazena posts do blog
- Estrutura relacional simples

### Nginx
- Atua como proxy reverso
- Distribui requisições entre frontend e backend
- Servidor web estático para arquivos do frontend

## Fluxo de Dados

1. Usuário acessa a aplicação via navegador
2. Nginx direciona requisições para frontend ou backend
3. Frontend faz chamadas AJAX para a API
4. Backend processa requisições e interage com o banco
5. Dados são retornados ao frontend via JSON

## Containerização

Cada componente roda em seu próprio container Docker:
- Isolamento de dependências
- Facilita deployment
- Ambiente consistente entre desenvolvimento e produção