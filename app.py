from flask import Flask, request, jsonify

app = Flask(__name__)

# Books list - ikkada anni books store avthai
books = []

# 1. GET API - Books anni chudataniki
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# 2. POST API - Kottha Book add cheyataniki
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    books.append(data)
    return jsonify({"message": "Book added successfully", "book": data}), 201

# 3. Home API - Server work avthundo leda ani check cheyataniki
@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Day 6 Task 2 - API Engine is Running!"})

if __name__ == '__main__':
    app.run(debug=True)
