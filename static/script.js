document.addEventListener('DOMContentLoaded', () => {
    const boardDiv = document.getElementById('board');
    const statusDiv = document.getElementById('status');
    const resetButton = document.getElementById('reset-button');
    
    let gameActive = true;
    let currentBoard;

    const updateBoard = (board) => {
        currentBoard = board;
        boardDiv.innerHTML = '';
        board.forEach((row, r) => {
            row.forEach((cell, c) => {
                const cellDiv = document.createElement('div');
                cellDiv.classList.add('cell');
                cellDiv.dataset.row = r;
                cellDiv.dataset.col = c;
                if (cell === 1) cellDiv.textContent = 'X';
                if (cell === -1) cellDiv.textContent = 'O';
                boardDiv.appendChild(cellDiv);
            });
        });
    };

    const handleResult = (data) => {
        updateBoard(data.board);
        if (data.done) {
            gameActive = false;
            if (data.winner === 1) statusDiv.textContent = 'You win! 🎉';
            else if (data.winner === -1) statusDiv.textContent = 'AI wins! 🤖';
            else statusDiv.textContent = 'It\'s a draw! 🤝';
        }
    };

    boardDiv.addEventListener('click', async (e) => {
        if (!gameActive || e.target.textContent !== '') return;
        const row = e.target.dataset.row;
        const col = e.target.dataset.col;

        const response = await fetch('/move', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ 
                row: parseInt(row), 
                col: parseInt(col),
                board: currentBoard
            }),
        });
        const data = await response.json();
        handleResult(data);
    });

    resetButton.addEventListener('click', async () => {
        const response = await fetch('/start', { method: 'POST' });
        const data = await response.json();
        updateBoard(data.board);
        statusDiv.textContent = '';
        gameActive = true;
    });

    resetButton.click();
});