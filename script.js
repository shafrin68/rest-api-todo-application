
async function loadTasks() {
    let res = await fetch("/api/tasks");
    let tasks = await res.json();

    document.getElementById("tasks").innerHTML =
        tasks.map(t => `
            <li>${t.task}
            <button onclick="deleteTask(${t.id})">Delete</button>
            </li>
        `).join("");
}

async function addTask() {
    let task = document.getElementById("task").value;

    if (!task.trim()) return alert("Enter a task");

    await fetch("/api/tasks", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({task})
    });

    document.getElementById("task").value = "";
    loadTasks();
}

async function deleteTask(id) {
    await fetch(`/api/tasks/${id}`, {method: "DELETE"});
    loadTasks();
}

loadTasks();
