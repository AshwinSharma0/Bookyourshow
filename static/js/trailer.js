function isValidYouTubeURL(url) {
    const pattern = /^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$/;
    return pattern.test(url);
}

function getYouTubeID(url) {
    const regExp = /v=([^&]+)/;
    const match = url.match(regExp);
    return match ? match[1] : null;
}
function isValidYouTubeURL(url) {

    const pattern = /^(https?:\/\/)?(www\.)?(youtube\.com|youtu\.be)\/.+$/;

    return pattern.test(url);
}
function getYouTubeID(url) {

    const regExp = /v=([^&]+)/;

    const match = url.match(regExp);

    return match ? match[1] : null;
}

function loadTrailer() {

    const url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ";

    if (!isValidYouTubeURL(url)) {
        alert("Invalid trailer URL");
        return;
    }

    const videoId = getYouTubeID(url);

    if (!videoId) {
        document.getElementById("trailer-container").innerHTML =
        "<p>Trailer not available</p>";
        return;
    }

    const iframe = document.createElement("iframe");

    iframe.src = "https://www.youtube.com/embed/" + videoId;
    iframe.width = "560";
    iframe.height = "315";
    iframe.loading = "lazy";
    iframe.allowFullscreen = true;

    document.getElementById("trailer-container").appendChild(iframe);
}
function loadTrailer() {

    const url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ";

    if (!isValidYouTubeURL(url)) {
        alert("Invalid trailer URL");
        return;
    }

    const videoId = getYouTubeID(url);

    if (!videoId) {

        document.getElementById("trailer-container").innerHTML =
        "<p>Trailer not available</p>";

        return;
    }

    const iframe = document.createElement("iframe");

    iframe.src = "https://www.youtube.com/embed/" + videoId;

    iframe.width = "560";
    iframe.height = "315";

    iframe.loading = "lazy";

    iframe.allowFullscreen = true;

    document.getElementById("trailer-container").innerHTML = "";

    document.getElementById("trailer-container").appendChild(iframe);
}