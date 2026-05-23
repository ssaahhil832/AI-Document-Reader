async function upload() {
    const file = document.getElementById("fileInput").files[0];
    let formData = new FormData();
    formData.append("file", file);

    await fetch("http://127.0.0.1:8000/upload", {
        method: "POST",
        body: formData
    });

    alert("Uploaded!");
}

async function ask() {
    const question = document.getElementById("question").value;

    const res = await fetch(`http://127.0.0.1:8000/ask?query=${question}`);
    const data = await res.json();

    document.getElementById("response").innerText = data.answer;
}