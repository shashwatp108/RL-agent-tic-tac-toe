# Dockerized Tic-Tac-Toe with a Reinforcement Learning Agent

This project demonstrates a full-stack web application where users can play Tic-Tac-Toe against an AI agent. The entire application, from the AI model training to the web server, is containerized using Docker and orchestrated with Docker Compose to ensure a reproducible and portable environment.

The core of the project is a Reinforcement Learning (RL) agent trained using the **Tabular Q-learning** algorithm. It learns an optimal strategy by playing against itself thousands of times and storing the learned values in a Q-table.

## How the AI Works

The agent's "brain" is a **Q-table**, which is essentially a large dictionary that maps a specific game board state to the "quality" of each possible move. The agent learns to fill this table during training.

* **The Policy (Epsilon-Greedy)**: The agent follows an epsilon-greedy policy to learn. This means it balances **exploration** (making random moves to discover new strategies) with **exploitation** (using its existing knowledge to make the best move). The "epsilon" value, or the probability of exploring, starts high and is gradually decayed, so the agent becomes more confident and less random as training progresses.
* **Efficient Training**: To make learning effective, the training process incorporates:
    1.  **Epsilon Decay**: The agent's randomness decreases over time, allowing it to converge on an optimal strategy.
    2.  **Symmetry Handling**: The agent treats all 8 symmetrical versions of a board state as a single "canonical" state. This reduces the problem space by a factor of 8, making learning dramatically faster and more effective.

## How Docker is Used

Docker is used to create a consistent and isolated environment for the entire application lifecycle.

* **`Dockerfile`**: This file is a blueprint that defines the environment. It starts with a base Python image, installs all necessary libraries from `requirements.txt`, and copies the application code into the image.
* **`docker-compose.yml`**: This file orchestrates the application. It uses the `Dockerfile` to build the image and then runs it as a container. It also handles:
    * **Port Mapping**: Exposes the Flask server's port (5000) so you can access the web application from your browser.
    * **Volume Mounting**: Creates a link between the `model_files` folder on your computer and the `/app/model` folder inside the container. This is crucial for persisting the trained AI model (`agent.joblib`) after the training container stops.

## Project Structure
```bash 
.
├── templates/
│   └── index.html      # Main HTML page for the game
├── static/
│   ├── style.css       # Styles for the game board
│   └── script.js       # Frontend logic
├── agent.py              # The RLAgent class definition
├── app.py                # The Flask web server
├── train.py              # Script to train the RL agent
├── game_logic.py         # Core rules and functions for Tic-Tac-Toe
├── Dockerfile            # Instructions to build the Docker image
├── docker-compose.yml    # Orchestrates the application
└── requirements.txt      # Python dependencies
```

## How to Run

### Prerequisites

* [Docker](https://www.docker.com/products/docker-desktop/) installed and running on your system.

### Step 1: Train the AI Agent

First, you must train the agent. This command runs a temporary container to execute the training script. The trained model (`agent.joblib`) will be saved into a new `model_files` directory on your computer.

```bash
docker compose run --rm tic-tac-toe-app python train.py
```

### Step 2: Run the Web Application
Once the agent is trained, start the web server.

```Bash
docker compose up
```
### Step 3: Play the Game!
Open your web browser and navigate to:

http://localhost:5000

To stop the application, press Ctrl + C in the terminal where docker compose up is running.