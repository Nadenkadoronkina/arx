from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

users_db = {}
counter = 1

MESSAGE_SERVICE_URL = os.getenv('MESSAGE_SERVICE_URL', 'http://message-service:5001')

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify(list(users_db.values()))

@app.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = users_db.get(user_id)
    if user:
        try:
            response = requests.get(f'{MESSAGE_SERVICE_URL}/messages/user/{user_id}')
            messages = response.json() if response.status_code == 200 else []
        except:
            messages = []
        user['messages'] = messages
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404

@app.route('/users', methods=['POST'])
def create_user():
    global counter
    data = request.get_json()
    user = {'id': counter, 'name': data.get('name'), 'email': data.get('email')}
    users_db[counter] = user
    counter += 1
    return jsonify(user), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)