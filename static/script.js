let uploadedCode = "";
let fileName = "";

document
.getElementById("fileInput")
.addEventListener("change", function(e){

    const file = e.target.files[0];

    fileName = file.name;

    const reader = new FileReader();

    reader.onload = function(event){

        uploadedCode = event.target.result;

        document.getElementById("codePreview")
        .textContent = uploadedCode;

        document.getElementById("fileDetails")
        .innerHTML = `
            <p><b>Filename:</b> ${file.name}</p>
            <p><b>Size:</b> ${file.size} bytes</p>
        `;
    };

    reader.readAsText(file);
});

async function reviewCode() {

    const file = document.getElementById("fileInput").files[0];

    const formData = new FormData();
    formData.append("file", file);

    const response = await fetch("/review", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    document.getElementById("reviewResult").innerHTML =
        data.review || data.error;
}
function formatReview(text){

    const sections = [
        "SUMMARY",
        "BUGS",
        "SECURITY",
        "PERFORMANCE",
        "CODE QUALITY",
        "RECOMMENDATIONS",
        "IMPROVED CODE"
    ];

    let html = text;

    sections.forEach(section => {

        html = html.replace(
            section,
            `<div class="report-section">
                <div class="report-title">${section}</div>`
        );

    });

    html += "</div>";

    return html;
}