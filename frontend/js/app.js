// Carregar posts na página inicial
if (window.location.pathname.endsWith('index.html') || window.location.pathname === '/') {
    loadPosts();
}

// Carregar post específico
if (window.location.pathname.includes('post.html')) {
    const urlParams = new URLSearchParams(window.location.search);
    const postId = urlParams.get('id');
    if (postId) {
        loadPost(postId);
    }
}

// Manipular formulário de novo post
const postForm = document.getElementById('post-form');
if (postForm) {
    postForm.addEventListener('submit', createPost);
}

async function loadPosts() {
    try {
        const response = await fetch('/api/posts');
        const posts = await response.json();
        displayPosts(posts);
    } catch (error) {
        console.error('Erro ao carregar posts:', error);
    }
}

async function loadPost(id) {
    try {
        const response = await fetch(`/api/posts/${id}`);
        const post = await response.json();
        displayPost(post);
    } catch (error) {
        console.error('Erro ao carregar post:', error);
    }
}

async function createPost(event) {
    event.preventDefault();
    const title = document.getElementById('title').value;
    const content = document.getElementById('content').value;

    try {
        const response = await fetch('/api/posts', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ title, content }),
        });

        if (response.ok) {
            window.location.href = 'index.html';
        }
    } catch (error) {
        console.error('Erro ao criar post:', error);
    }
}

function displayPosts(posts) {
    const container = document.getElementById('posts-container');
    container.innerHTML = posts.map(post => `
        <div class="post">
            <h2><a href="post.html?id=${post.id}">${post.title}</a></h2>
            <p>${post.content.substring(0, 200)}...</p>
            <small>${new Date(post.created_at).toLocaleDateString()}</small>
        </div>
    `).join('');
}

function displayPost(post) {
    const container = document.getElementById('post-content');
    container.innerHTML = `
        <h1>${post.title}</h1>
        <p>${post.content}</p>
        <small>${new Date(post.created_at).toLocaleDateString()}</small>
    `;
}