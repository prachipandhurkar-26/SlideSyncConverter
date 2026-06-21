document.getElementById("cta-button").addEventListener("click", function() {
    window.location.href = "upload-image.html";
});


// Simulate file upload functionality
function uploadFile() {
    alert("Redirecting to upload image file page.");
    window.location.href = "upload-image.html";
}


function convertFile() {
    alert("Redirecting to file conversion page.");
    window.location.href = "convert-file.html";
}


function modifyFile() {
    alert("Redirecting to file modification page.");
    window.location.href = "modify-file.html";
}


// Example of smooth scroll (optional)
document.querySelectorAll('nav a').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});