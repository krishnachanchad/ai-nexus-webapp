document.addEventListener('DOMContentLoaded', () => {
    const btnGenerate = document.getElementById('btn-generate-image');
    const btnTransform = document.getElementById('btn-transform-image');
    
    const promptInput = document.getElementById('image-prompt');
    const styleSelect = document.getElementById('image-style');
    const fileUpload = document.getElementById('image-upload');
    
    const loadingDiv = document.getElementById('image-loading');
    const resultDiv = document.getElementById('image-result');
    const placeholderDiv = document.getElementById('image-placeholder');
    const generatedImg = document.getElementById('generated-img');
    const downloadBtn = document.getElementById('download-img-btn');
    
    // Generate Text to Image
    btnGenerate.addEventListener('click', async () => {
        const prompt = promptInput.value.trim();
        const style = styleSelect.value;
        
        if (!prompt) {
            showToast("Please enter a prompt!");
            return;
        }
        
        setLoadingState(true);
        
        try {
            const response = await fetch('/api/generate-image', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt, style })
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Pollinations image generation returns a URL that renders the image
                // To avoid caching issues during fast generation, we append a timestamp
                generatedImg.src = data.image_url + "&t=" + new Date().getTime();
                generatedImg.onload = () => {
                    downloadBtn.href = data.image_url;
                    setLoadingState(false, true);
                };
            } else {
                showToast(data.error || "Generation failed.");
                setLoadingState(false, false);
            }
        } catch (err) {
            showToast("Network error. Please try again.");
            setLoadingState(false, false);
        }
    });

    // Transform Uploaded Image
    btnTransform.addEventListener('click', async () => {
        const file = fileUpload.files[0];
        const style = styleSelect.value;
        
        if (!file) {
            showToast("Please choose an image file first.");
            return;
        }
        
        const formData = new FormData();
        formData.append('image', file);
        formData.append('style', style);
        
        setLoadingState(true);
        
        try {
            const response = await fetch('/api/transform-image', {
                method: 'POST',
                body: formData
            });
            
            const data = await response.json();
            
            if (data.success) {
                generatedImg.src = data.image_url + "?t=" + new Date().getTime();
                generatedImg.onload = () => {
                    downloadBtn.href = data.image_url;
                    setLoadingState(false, true);
                };
            } else {
                showToast(data.error || "Transformation failed.");
                setLoadingState(false, false);
            }
        } catch (err) {
            showToast("Network error. Please try again.");
            setLoadingState(false, false);
        }
    });

    // UI Helper
    function setLoadingState(isLoading, hasResult = false) {
        if (isLoading) {
            loadingDiv.classList.remove('hidden');
            resultDiv.classList.add('hidden');
            placeholderDiv.classList.add('hidden');
        } else {
            loadingDiv.classList.add('hidden');
            if (hasResult) {
                resultDiv.classList.remove('hidden');
                placeholderDiv.classList.add('hidden');
            } else {
                resultDiv.classList.add('hidden');
                placeholderDiv.classList.remove('hidden');
            }
        }
    }
    
    // File upload label update
    fileUpload.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            const fileName = e.target.files[0].name;
            document.querySelector('.upload-label span').textContent = fileName;
        }
    });
});
