from agent import RLAgent
from game_logic import create_board, check_winner, is_full, get_possible_moves, get_canonical_state
from joblib import dump
import os

def train(episodes=50000):
    start_epsilon = 1.0
    min_epsilon = 0.01
    decay_rate = start_epsilon / (episodes * 0.8)

    agent = RLAgent(epsilon=start_epsilon)
    
    print("🤖 Starting smart training with symmetry and Epsilon Decay...")

    for episode in range(episodes):
        board = create_board()
        done = False
        turn = 1
        
        while not done:
            state = get_canonical_state(board)
            possible_moves = get_possible_moves(board)
            if not possible_moves:
                break
            
            action = agent.choose_action(state, possible_moves)
            
            row, col = action
            board[row, col] = turn
            
            winner = check_winner(board)
            full = is_full(board)
            
            reward = -0.01
            if winner != 0:
                reward = 1 if winner == turn else -1
                done = True
            elif full:
                reward = 0.5
                done = True
            
            next_state = get_canonical_state(board)
            next_possible_moves = get_possible_moves(board)
            
            agent.learn(state, action, reward, next_state, next_possible_moves)
            
            turn *= -1

        if agent.epsilon > min_epsilon:
            agent.epsilon -= decay_rate

        if episode % 5000 == 0:
            print(f"Episode {episode}... Current Epsilon: {agent.epsilon:.4f}")

    agent.epsilon = 0.0
    
    output_dir = "/app/model"
    os.makedirs(output_dir, exist_ok=True)
    model_path = os.path.join(output_dir, "agent.joblib")
    
    dump(agent, model_path)
    print(f"✅ Training complete. Agent saved to {model_path}.")

if __name__ == "__main__":
    train()