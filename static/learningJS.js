document.getElementById('message').textContent = ("Hello from the JS file!");
const leagueID = document.getElementById('leagueID');
const srchButton = document.getElmentById('button');


fetch('/api/player-stats?leagueID=${leagueID}')
    .then(response => response.json())
    .then(stats => {
        document.getElementById("Manager").textContent = stats.Manager;


    }).catch(error => {
        console.error("Error fetching data:", error);
    })
