DASHBOARD_HTML = """
<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Martin's Monitoring Dashboard</title>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bulma@1.0.2/css/bulma.min.css">
</head>
<body>
<nav class="navbar is-dark has-shadow" role="navigation" aria-label="main navigation">
    <div class="container">
        <div class="navbar-brand">
            <a class="navbar-item has-text-weight-bold" href="#">
                Martin's Monitoring Dashboard
            </a>
            <a role="button" class="navbar-burger" aria-label="menu" aria-expanded="false" data-target="main-nav">
                <span aria-hidden="true"></span>
                <span aria-hidden="true"></span>
                <span aria-hidden="true"></span>
                <span aria-hidden="true"></span>
            </a>
        </div>
        <div id="main-nav" class="navbar-menu">
            <div class="navbar-start">
                <a class="navbar-item is-active" href="#overview">Overview</a>
                <a class="navbar-item" href="#camera">Live camera</a>
                <a class="navbar-item" href="#history">Fall history</a>
            </div>
            <div class="navbar-end">
                <div class="navbar-item">
                    <span class="tag is-medium is-dark" id="clock">Connecting...</span>
                </div>
            </div>
        </div>
    </div>
</nav>
<section class="section" id="overview">
    <div class="container">
        <div class="mb-5">
            <h1 class="title is-4">Home monitoring</h1>
            <p class="subtitle is-6 has-text-grey">Live camera and fall detection for Martin</p>
        </div>
        <div class="columns">
            <div class="column">
                <div class="box">
                    <p class="heading has-text-grey">Raspberry Pi camera</p>
                    <span class="tag is-medium is-danger" id="camera-status">Connecting</span>
                </div>
            </div>
            <div class="column">
                <div class="box">
                    <p class="heading has-text-grey">Fall detection</p>
                    <span class="tag is-medium is-success" id="fall-status">Monitoring</span>
                </div>
            </div>
            <div class="column">
                <div class="box">
                    <p class="heading has-text-grey">Recorded alerts</p>
                    <p class="title is-4" id="event-count">0</p>
                </div>
            </div>
        </div>
        <div class="notification is-danger is-hidden" id="fall-alert">
            <p class="title is-5 mb-2">Fall detected</p>
            <p id="fall-message">A possible fall has been detected.</p>
        </div>
        <div class="columns">
            <div class="column is-two-thirds" id="camera">
                <div class="card">
                    <header class="card-header">
                        <p class="card-header-title">Live camera</p>
                        <div class="card-header-icon">
                            <span class="tag is-light" id="feed-status">Waiting for feed</span>
                        </div>
                    </header>
                    <div class="card-image has-background-black">
                        <figure class="image">
                            <img id="camera-feed" src="/video_feed" alt="Live Raspberry Pi camera feed">
                        </figure>
                    </div>
                </div>
            </div>
            <div class="column" id="history">
                <nav class="panel">
                    <p class="panel-heading">Fall history</p>
                    <div id="events">
                        <div class="panel-block has-text-grey">No falls detected.</div>
                    </div>
                </nav>
            </div>
        </div>
    </div>
</section>
<footer class="footer">
    <div class="content has-text-centered has-text-grey">
        <p>Martin's Smart Home Monitoring System</p>
    </div>
</footer>
<script>
document.querySelectorAll(".navbar-burger").forEach(burger => {
    burger.addEventListener("click", () => {
        const menu = document.getElementById(burger.dataset.target);
        burger.classList.toggle("is-active");
        menu.classList.toggle("is-active");
        burger.setAttribute("aria-expanded", burger.classList.contains("is-active"));
    });
});

const cameraFeed = document.getElementById("camera-feed");
const feedStatus = document.getElementById("feed-status");

cameraFeed.onerror = () => {
    feedStatus.textContent = "Feed unavailable";
    feedStatus.className = "tag is-danger is-light";
};

cameraFeed.onload = () => {
    feedStatus.textContent = "Live";
    feedStatus.className = "tag is-success is-light";
};

function updateClock() {
    document.getElementById("clock").textContent = new Date().toLocaleString();
}

function setCameraStatus(text, ok) {
    const el = document.getElementById("camera-status");
    el.textContent = text;
    el.className = "tag is-medium " + (ok ? "is-success" : "is-danger");
}

function updateDashboard() {
    fetch("/dashboard-data")
        .then(response => response.json())
        .then(data => {
            setCameraStatus(data.camera_online ? "Connected" : "Disconnected", data.camera_online);

            const fallStatus = document.getElementById("fall-status");
            fallStatus.textContent = data.fall_active ? "Fall detected" : "Monitoring";
            fallStatus.className = "tag is-medium " + (data.fall_active ? "is-danger" : "is-success");

            document.getElementById("event-count").textContent = data.events.length;

            const alert = document.getElementById("fall-alert");

            if (data.fall_active) {
                alert.classList.remove("is-hidden");
                document.getElementById("fall-message").textContent =
                    "Possible fall detected at " + data.last_fall;
            } else {
                alert.classList.add("is-hidden");
            }

            const events = document.getElementById("events");

            if (data.events.length === 0) {
                events.innerHTML = '<div class="panel-block has-text-grey">No falls detected.</div>';
            } else {
                events.innerHTML = data.events.slice(0, 10).map(event => `
                    <div class="panel-block">
                        <div>
                            <p class="has-text-danger has-text-weight-semibold">Possible fall detected</p>
                            <p class="is-size-7 has-text-grey">${event.time} · Minifigure ${event.id}</p>
                        </div>
                    </div>
                `).join("");
            }
        })
        .catch(() => {
            setCameraStatus("Server unavailable", false);
        });
}

updateClock();
updateDashboard();
setInterval(updateClock, 1000);
setInterval(updateDashboard, 1000);
</script>
</body>
</html>
"""  # AI slop i didnt have time.
