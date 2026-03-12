CREATE TABLE IF NOT EXISTS posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content LONGTEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO posts (title, content) VALUES
('Bem-vindo ao TF03 Blog', 'Este é o primeiro post do nosso blog. Aqui você encontrará conteúdo interessante sobre tecnologia e desenvolvimento.'),
('Sobre o Projeto', 'TF03 é um projeto que demonstra orquestração de múltiplos serviços usando Docker Compose com frontend, backend e banco de dados.');