document.addEventListener('DOMContentLoaded', () => {
    const btnGenerate = document.getElementById('btn-generate-plan');
    const resultDiv = document.getElementById('fitness-result');
    
    btnGenerate.addEventListener('click', async () => {
        const height = document.getElementById('fit-height').value;
        const weight = document.getElementById('fit-weight').value;
        const age = document.getElementById('fit-age').value;
        const gender = document.getElementById('fit-gender').value;
        const activity = document.getElementById('fit-activity').value;
        const goal = document.getElementById('fit-goal').value;
        
        if (!height || !weight || !age) {
            showToast("Please fill in height, weight, and age.");
            return;
        }
        
        try {
            const response = await fetch('/api/generate-workout', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ height, weight, age, gender, activity, goal })
            });
            
            const data = await response.json();
            
            if (data.success) {
                renderFitnessPlan(data.plan);
                resultDiv.classList.remove('hidden');
            } else {
                showToast(data.error || "Failed to generate plan.");
            }
        } catch (err) {
            showToast("Network error while generating plan.");
        }
    });
    
    function renderFitnessPlan(plan) {
        // Metrics
        document.getElementById('res-bmi').textContent = plan.metrics.bmi;
        document.getElementById('res-bmr').textContent = plan.metrics.bmr;
        document.getElementById('res-tdee').textContent = plan.metrics.target_calories;
        
        // Macros
        document.getElementById('res-protein').textContent = plan.macros.protein + 'g';
        document.getElementById('res-carbs').textContent = plan.macros.carbs + 'g';
        document.getElementById('res-fats').textContent = plan.macros.fats + 'g';
        
        // Visual Bars
        const totalMacros = plan.macros.protein + plan.macros.carbs + plan.macros.fats;
        const pPct = (plan.macros.protein / totalMacros) * 100;
        const cPct = (plan.macros.carbs / totalMacros) * 100;
        const fPct = (plan.macros.fats / totalMacros) * 100;
        
        document.querySelector('.bar.protein').style.width = pPct + '%';
        document.querySelector('.bar.carbs').style.width = cPct + '%';
        document.querySelector('.bar.fats').style.width = fPct + '%';
        
        // Schedule
        const list = document.getElementById('workout-list');
        list.innerHTML = '';
        plan.schedule.forEach(day => {
            const li = document.createElement('li');
            li.innerHTML = `
                <h5>${day.day}: ${day.routine}</h5>
                <p>${day.details}</p>
            `;
            list.appendChild(li);
        });
    }
});
