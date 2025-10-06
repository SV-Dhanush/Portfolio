document.getElementById("todoForm").onsubmit = async function (e) {
  e.preventDefault();

  const formData = new FormData(this);
  const response = await fetch("/add", { method: "POST", body: formData });
  const data = await response.json();

  alert(data.message || data.error);
  location.reload(); // Refresh page to show new task
};
