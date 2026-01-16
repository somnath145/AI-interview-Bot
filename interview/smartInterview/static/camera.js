const video = document.getElementById('videoElement');

// Check for browser support
if (navigator.mediaDevices && navigator.mediaDevices.getUserMedia) {
    // Request access to the video stream (and optionally audio)
    navigator.mediaDevices.getUserMedia({ video: true, audio: false })
        .then(function(stream) {
            // Success callback: attach the stream to the video element
            video.srcObject = stream;
            video.onloadedmetadata = function(e) {
                video.play();
            };
        })
        .catch(function(err) {
            // Error callback: handle cases where permission is denied or no camera found
            console.error("The following error occurred: " + err.name, err);
        });
} else {
    console.error("getUserMedia not supported on your browser!");
}
