async function loadNotes() {
    const res = await fetch("/notes");
    const notes = await res.json();

    let html = "";

    notes.forEach(note => {
        html += `
        <li>
            ${note.title}
            <button onclick="deleteNote(${note.id})">Delete</button>
        </li>`;
    });

    document.getElementById("notes").innerHTML = html;
}

async function addNote() {

    const title = document.getElementById("note").value;

    await fetch("/notes", {
        method: "POST",
        headers: {
            "Content-Type":"application/json"
        },
        body: JSON.stringify({title})
    });

    document.getElementById("note").value = "";

    loadNotes();
}

async function deleteNote(id){

    await fetch("/notes/"+id,{
        method:"DELETE"
    });

    loadNotes();
}

loadNotes();