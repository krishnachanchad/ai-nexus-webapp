document.addEventListener('DOMContentLoaded', () => {
    const btnGenerate = document.getElementById('btn-generate-poem');
    const topicInput = document.getElementById('poem-topic');
    const emotionSelect = document.getElementById('poem-emotion');
    const formSelect = document.getElementById('poem-form');
    
    const loadingDiv = document.getElementById('poem-loading');
    const resultDiv = document.getElementById('poem-result');
    const placeholderDiv = document.getElementById('poem-placeholder');
    const poemDisplay = document.getElementById('generated-poem');
    
    const btnRead = document.getElementById('btn-read-poem');
    const btnCopy = document.getElementById('btn-copy-poem');
    
    let currentSpeech = null;
    
    btnGenerate.addEventListener('click', async () => {
        const topic = topicInput.value.trim() || 'life and time';
        const emotion = emotionSelect.value;
        const form = formSelect.value;
        
        setLoadingState(true);
        
        try {
            const response = await fetch('/api/generate-poem', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ topic, emotion, form })
            });
            
            const data = await response.json();
            
            if (data.success) {
                poemDisplay.textContent = data.poem;
                setLoadingState(false, true);
                
                // Adjust styling based on emotion
                updateCardTheme(emotion);
                
            } else {
                showToast("Generation failed.");
                setLoadingState(false, false);
            }
        } catch (err) {
            showToast("Network error. Using offline fallback.");
            // Offline fallback
            poemDisplay.textContent = "The servers sleep,\nThe connections weep.\nBut poetry flows,\nWhere the AI goes.";
            setLoadingState(false, true);
        }
    });

    btnCopy.addEventListener('click', () => {
        navigator.clipboard.writeText(poemDisplay.textContent).then(() => {
            showToast("Poem copied to clipboard!");
        });
    });

    btnRead.addEventListener('click', () => {
        if ('speechSynthesis' in window) {
            if (window.speechSynthesis.speaking) {
                window.speechSynthesis.cancel();
                btnRead.innerHTML = '<i class="fa-solid fa-volume-high"></i> Listen';
                return;
            }
            
            const text = poemDisplay.textContent;
            currentSpeech = new SpeechSynthesisUtterance(text);
            
            // Adjust pitch/rate slightly based on emotion
            const emotion = emotionSelect.value;
            if (emotion === 'melancholic') {
                currentSpeech.rate = 0.85;
                currentSpeech.pitch = 0.9;
            } else if (emotion === 'happy') {
                currentSpeech.rate = 1.1;
                currentSpeech.pitch = 1.2;
            }
            
            currentSpeech.onend = () => {
                btnRead.innerHTML = '<i class="fa-solid fa-volume-high"></i> Listen';
            };
            
            btnRead.innerHTML = '<i class="fa-solid fa-stop"></i> Stop';
            window.speechSynthesis.speak(currentSpeech);
        } else {
            showToast("Text-to-speech not supported in this browser.");
        }
    });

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
    
    function updateCardTheme(emotion) {
        const card = document.querySelector('.poem-result-card');
        card.style.background = ''; // reset
        
        const themes = {
            'melancholic': 'linear-gradient(to bottom right, rgba(15, 23, 42, 0.9), rgba(30, 58, 138, 0.6))',
            'happy': 'linear-gradient(to bottom right, rgba(254, 240, 138, 0.2), rgba(245, 158, 11, 0.4))',
            'romantic': 'linear-gradient(to bottom right, rgba(159, 18, 57, 0.5), rgba(225, 29, 72, 0.3))',
            'mysterious': 'linear-gradient(to bottom right, rgba(76, 29, 149, 0.5), rgba(0, 0, 0, 0.8))',
            'heroic': 'linear-gradient(to bottom right, rgba(180, 83, 9, 0.5), rgba(127, 29, 29, 0.5))'
        };
        
        if (themes[emotion]) {
            card.style.background = themes[emotion];
        }
    }
});
