from flask import Flask, jsonify, request  # Added 'request' here
from flask_cors import CORS
from contexto_crossword import process_guess  # Import your new function
from os import environ


app = Flask(__name__)
CORS(app)


# Notice we changed 'GET' to 'POST'
@app.route('/api/submit_guess', methods=['POST'])
def submit_guess():
    # 1. Grab the JSON data sent by the frontend
    incoming_data = request.json

    # 2. Extract the specific variables (with fallback defaults just in case)
    user_guess = incoming_data.get('guess', '')

    # 3. Pass those variables to your Python script
    result = process_guess(user_guess)

    # 4. Send the result back to the frontend
    return jsonify(result)


if __name__ == '__main__':
    port = int(environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)