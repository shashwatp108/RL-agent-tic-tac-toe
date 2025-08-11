from flask import Flask, jsonify, request, render_template # Import render_template
from joblib import load
from game_logic import create_board, check_winner, is_full, get_possible_moves, get_canonical_state
import numpy as np
import os

app = Flask(__name__) # Flask automatically finds the 'static' and 'templates' folders

model_path = "/app/model/agent.joblib"

if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at {model_path}. Please run the training script first.")

agent = load(model_path)
agent.epsilon = 0

@app.route('/')
def home():
    # This will find and render index.html from your 'templates' folder
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start_game():
    board = create_board()
    return jsonify({'board': board.tolist()})

@app.route('/move', methods=['POST'])
def player_move():
    data = request.json
    board = np.array(data['board'])
    row, col = data['row'], data['col']
    
    if board[row, col] == 0:
        board[row, col] = 1
    
    winner = check_winner(board)
    if winner != 0 or is_full(board):
        return jsonify({'board': board.tolist(), 'winner': int(winner), 'done': True})

    state = get_canonical_state(board)
    possible_moves = get_possible_moves(board)
    if possible_moves:
        action = agent.choose_action(state, possible_moves)
        if action:
            board[action[0], action[1]] = -1

    winner = check_winner(board)
    done = winner != 0 or is_full(board)
    
    return jsonify({'board': board.tolist(), 'winner': int(winner), 'done': bool(done)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)