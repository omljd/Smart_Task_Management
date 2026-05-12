const socket = io();

socket.on('connect', () => {
    socket.emit('join', {});
});

socket.on('task_update', (data) => {
    console.log('Task update received:', data);
    updateStats();
    // For simplicity, we'll reload the task list or just the page
    // but in a real app we'd update the DOM dynamically
    location.reload(); 
});

async function updateStats() {
    const res = await fetch('/api/stats');
    const stats = await res.json();
    
    document.getElementById('total-tasks').innerText = stats.total;
    document.getElementById('completed-tasks').innerText = stats.completed;
    document.getElementById('pending-tasks').innerText = stats.pending;
    document.getElementById('completion-rate').innerText = stats.completion_rate + '%';
}

async function addTask(event) {
    event.preventDefault();
    const formData = new FormData(event.target);
    const data = Object.fromEntries(formData.entries());

    const res = await fetch('/api/tasks', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data)
    });

    if (res.ok) {
        closeModal();
        event.target.reset();
    }
}

async function toggleTaskStatus(taskId, currentStatus) {
    const newStatus = currentStatus === 'Pending' ? 'Completed' : 'Pending';
    await fetch(`/api/tasks/${taskId}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ status: newStatus })
    });
}

async function deleteTask(taskId) {
    if (confirm('Are you sure you want to delete this task?')) {
        await fetch(`/api/tasks/${taskId}`, { method: 'DELETE' });
    }
}

function openModal() {
    document.getElementById('taskModal').style.display = 'flex';
}

function closeModal() {
    document.getElementById('taskModal').style.display = 'none';
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('taskModal');
    if (event.target == modal) {
        closeModal();
    }
}
