let latestUserData = {};

// Make sendUserData global so iframe can call it
async function sendUserData(gameStats) {
    latestUserData = gameStats;

    let response = await fetch('http://127.0.0.1:5000/predict_cog', {
        method: 'POST',
        headers: {'Content-Type':'application/json'},
        body: JSON.stringify(gameStats)
    });
    let result = await response.json();

    // Switch to report tab
    tabs[1].click();

    // Update remarks
    document.getElementById("remarks").innerHTML = `
        Your cognitive score is <strong>${result.score}</strong>.<br>
        Suggestions: ${result.suggestions}
    `;

    // Line chart - cognitive score per round
    const ctxLine = document.getElementById('lineChart').getContext('2d');
    new Chart(ctxLine, {
        type:'line',
        data:{
            labels: result.history.rounds,
            datasets:[{
                label:'Cognitive Score',
                data: result.history.scores,
                borderColor:'#4a90e2',
                fill:false
            }]
        }
    });

    // Bar chart - average per game
    const ctxBar = document.getElementById('barChart').getContext('2d');
    new Chart(ctxBar,{
        type:'bar',
        data:{
            labels:['Game1','Game2','Game3'],
            datasets:[{
                label:'Average Score',
                data: result.history.avg_per_game,
                backgroundColor:['#e74c3c','#2ecc71','#f39c12']
            }]
        }
    });
}
window.sendUserData = sendUserData; // expose globally

// Tabs
const tabs = document.querySelectorAll('.tab-btn');
const contents = document.querySelectorAll('.tab-content');
tabs.forEach(tab => {
    tab.addEventListener('click', () => {
        tabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        contents.forEach(c => c.classList.remove('active'));
        document.getElementById(tab.dataset.tab).classList.add('active');
    });
});

// Load game in iframe
function startGame(gameFolder) {
    const container = document.getElementById("game-container");
    container.innerHTML = `<iframe src="./${gameFolder}/index.html" width="100%" height="500px" frameborder="0"></iframe>`;
}
