from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

def get_db_connection():
    conn = mysql.connector.connect(
        host=os.getenv('DB_HOST', 'database'),
        database=os.getenv('DB_NAME', 'blogdb'),
        user=os.getenv('DB_USER', 'bloguser'),
        password=os.getenv('DB_PASSWORD', 'blogpass')
    )
    return conn

@app.route('/health', methods=['GET'])
def health():
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({'status': 'healthy'}), 200
    except:
        return jsonify({'status': 'unhealthy'}), 500

@app.route('/api/posts', methods=['GET'])
def get_posts():
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute('SELECT id, title, content, created_at FROM posts ORDER BY created_at DESC')
    posts = cur.fetchall()
    cur.close()
    conn.close()

    posts_list = []
    for post in posts:
        posts_list.append({
            'id': post['id'],
            'title': post['title'],
            'content': post['content'],
            'created_at': post['created_at'].isoformat() if post['created_at'] else None
        })

    return jsonify(posts_list)

@app.route('/api/posts', methods=['POST'])
def create_post():
    data = request.get_json()
    title = data['title']
    content = data['content']

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO posts (title, content) VALUES (%s, %s)',
                (title, content))
    post_id = cur.lastrowid
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'id': post_id, 'message': 'Post criado com sucesso'}), 201

@app.route('/api/posts/<int:post_id>', methods=['GET'])
def get_post(post_id):
    conn = get_db_connection()
    cur = conn.cursor(dictionary=True)
    cur.execute('SELECT id, title, content, created_at FROM posts WHERE id = %s', (post_id,))
    post = cur.fetchone()
    cur.close()
    conn.close()

    if post:
        return jsonify({
            'id': post['id'],
            'title': post['title'],
            'content': post['content'],
            'created_at': post['created_at'].isoformat() if post['created_at'] else None
        })
    else:
        return jsonify({'error': 'Post não encontrado'}), 404

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    data = request.get_json()
    title = data['title']
    content = data['content']

    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('UPDATE posts SET title = %s, content = %s WHERE id = %s',
                (title, content, post_id))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'Post atualizado com sucesso'})

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute('DELETE FROM posts WHERE id = %s', (post_id,))
    conn.commit()
    cur.close()
    conn.close()

    return jsonify({'message': 'Post deletado com sucesso'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)