const uploadBox = document.getElementById('upload-box');
const fileInput = document.getElementById('file-input');
const loading = document.getElementById('loading');
const errorMessage = document.getElementById('error-message');

// Drag and drop functionality
uploadBox.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadBox.classList.add('drag-over');
});

uploadBox.addEventListener('dragleave', () => {
    uploadBox.classList.remove('drag-over');
});

uploadBox.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadBox.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        handleFile(files[0]);
    }
});

// Click to upload
uploadBox.addEventListener('click', () => {
    fileInput.click();
});

fileInput.addEventListener('change', (e) => {
    if (e.target.files.length > 0) {
        handleFile(e.target.files[0]);
    }
});

function handleFile(file) {
    // Validate file type
    if (!file.name.endsWith('.txt')) {
        showError('Please upload a .txt file');
        return;
    }

    // Validate file size (16MB max)
    if (file.size > 16 * 1024 * 1024) {
        showError('File size must be less than 16MB');
        return;
    }

    // Hide error message
    hideError();
    
    // Show loading
    uploadBox.style.display = 'none';
    loading.style.display = 'block';

    // Create FormData
    const formData = new FormData();
    formData.append('file', file);

    // Upload and process file
    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Store data in sessionStorage
            sessionStorage.setItem('summaryData', JSON.stringify({
                original_text: data.original_text,
                summarized_text: data.summarized_text,
                summary_filename: data.summary_filename
            }));
            
            // Redirect to results page
            window.location.href = '/result';
        } else {
            showError(data.error || 'An error occurred while processing the file');
            uploadBox.style.display = 'block';
            loading.style.display = 'none';
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showError('Network error. Please try again.');
        uploadBox.style.display = 'block';
        loading.style.display = 'none';
    });
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

function hideError() {
    errorMessage.style.display = 'none';
}


