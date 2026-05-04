let allPackets = [];
let interval = null;

function start(){
    fetch('/start');

    // Prevent multiple intervals
    if (!interval) {
        interval = setInterval(load, 1000); // refresh every 1 second
    }
}

function stop(){
    fetch('/stop');

    if (interval) {
        clearInterval(interval);
        interval = null;
    }
}

function load(){
    // PACKETS
    fetch('/packets')
    .then(res => res.json())
    .then(data => {
        allPackets = data;
        display(data);
    });

    // STATS
    fetch('/stats')
    .then(res => res.json())
    .then(data => {
        document.getElementById("stats").innerHTML =
        `Total: ${data.total} | TCP: ${data.tcp} | UDP: ${data.udp} | ICMP: ${data.icmp} | Avg Size: ${data.avg}`;
    });

    // LOGS
    fetch('/logs')
    .then(res => res.json())
    .then(data => {
        document.getElementById("logs").innerHTML = data.join("<br>");
    });
}

function display(data){
    let table = document.getElementById("table");

    table.innerHTML = `
    <tr>
        <th>Time</th>
        <th>Source</th>
        <th>Destination</th>
        <th>Protocol</th>
        <th>Size</th>
        <th>Service</th>
    </tr>`;

    data.forEach(p => {
        table.innerHTML += `
        <tr>
            <td>${p.time}</td>
            <td>${p.src}</td>
            <td>${p.dst}</td>
            <td>${p.protocol}</td>
            <td>${p.size}</td>
            <td>${p.service}</td>
        </tr>`;
    });
}

function applyFilter(){
    let proto = document.getElementById("protocol").value;
    let src = document.getElementById("src").value;
    let dst = document.getElementById("dst").value;

    let filtered = allPackets.filter(p =>
        (proto === "" || p.protocol === proto) &&
        (src === "" || p.src.includes(src)) &&
        (dst === "" || p.dst.includes(dst))
    );

    display(filtered);
}

function resetFilter(){
    document.getElementById("protocol").value = "";
    document.getElementById("src").value = "";
    document.getElementById("dst").value = "";

    display(allPackets);
}
