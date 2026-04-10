from flask import Flask, request, jsonify

app = Flask(__name__)

messages_db = []
counter = 1

@app.route('/messages', methods=['GET'])
def get_messages():
    return jsonify(messages_db)

@app.route('/messages', methods=['POST'])
def create_message():
    global counter
    data = request.get_json()
    message = {'id': counter, 'user_id': data.get('user_id'), 'text': data.get('text'), 'created_at': data.get('created_at', '')}
    messages_db.append(message)
    counter += 1
    return jsonify(message), 201

@app.route('/messages/user/<int:user_id>', methods=['GET'])
def get_user_messages(user_id):
    user_messages = [m for m in messages_db if m['user_id'] == user_id]
    return jsonify(user_messages)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)