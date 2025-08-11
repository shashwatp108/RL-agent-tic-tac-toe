import numpy as np
import random
from collections import defaultdict

# --- HELPER FUNCTION FOR PICKLING ---
# This named function replaces the lambda and can be saved correctly.
def _create_float_defaultdict():
    return defaultdict(float)
# ------------------------------------

class RLAgent:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=1.0):
        # We now use our named helper function here
        self.q_table = defaultdict(_create_float_defaultdict)
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def get_q_value(self, state, action):
        return self.q_table[state][action]

    def choose_action(self, state, possible_moves):
        if not possible_moves:
            return None
        if random.uniform(0, 1) < self.epsilon:
            return random.choice(possible_moves) # Explore
        else:
            q_values = {move: self.get_q_value(state, move) for move in possible_moves}
            return max(q_values, key=q_values.get) # Exploit

    def learn(self, state, action, reward, next_state, next_possible_moves):
        old_value = self.get_q_value(state, action)
        if not next_possible_moves:
            next_max = 0
        else:
            next_max = max(self.get_q_value(next_state, move) for move in next_possible_moves)
        
        new_value = old_value + self.alpha * (reward + self.gamma * next_max - old_value)
        self.q_table[state][action] = new_value