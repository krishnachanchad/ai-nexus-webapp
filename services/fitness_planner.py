def calculate_bmr(weight, height, age, gender):
    # Mifflin-St Jeor Equation
    if gender.lower() == 'male':
        return (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        return (10 * weight) + (6.25 * height) - (5 * age) - 161

def calculate_tdee(bmr, activity_level):
    multipliers = {
        'sedentary': 1.2,       # Little or no exercise
        'light': 1.375,         # Light exercise 1-3 days/week
        'moderate': 1.55,       # Moderate exercise 3-5 days/week
        'active': 1.725,        # Heavy exercise 6-7 days/week
        'very_active': 1.9      # Very heavy exercise, physical job
    }
    return bmr * multipliers.get(activity_level.lower(), 1.2)

def generate_fitness_plan(height, weight, age, gender, activity, goal):
    bmi = round(weight / ((height / 100) ** 2), 1)
    bmr = round(calculate_bmr(weight, height, age, gender))
    tdee = round(calculate_tdee(bmr, activity))
    
    # Adjust calories based on goal
    target_calories = tdee
    if goal == 'weight_loss':
        target_calories = tdee - 500
    elif goal == 'muscle_gain':
        target_calories = tdee + 300
    
    # Calculate macros
    protein = round((weight * 2.2) if goal == 'muscle_gain' else (weight * 1.8)) # grams
    fats = round((target_calories * 0.25) / 9) # grams
    carbs = round((target_calories - (protein * 4) - (fats * 9)) / 4) # grams

    # Generate Workout Plan based on goal
    workout_plan = {
        "weight_loss": [
            {"day": "Monday", "routine": "Full Body HIIT", "details": "45 mins High Intensity Interval Training (Burpees, Mountain Climbers, Jump Squats)"},
            {"day": "Tuesday", "routine": "Active Recovery", "details": "45 mins brisk walking or light jogging"},
            {"day": "Wednesday", "routine": "Upper Body & Core", "details": "Pushups, Dumbbell Rows, Planks (3 sets x 15 reps)"},
            {"day": "Thursday", "routine": "Cardio", "details": "30 mins cycling or swimming"},
            {"day": "Friday", "routine": "Lower Body", "details": "Squats, Lunges, Glute Bridges (4 sets x 15 reps)"},
            {"day": "Saturday", "routine": "Long Steady State Cardio", "details": "60 mins hiking or brisk walking"},
            {"day": "Sunday", "routine": "Rest", "details": "Stretching & Yoga"}
        ],
        "muscle_gain": [
            {"day": "Monday", "routine": "Push Day (Chest, Shoulders, Triceps)", "details": "Bench Press, Overhead Press, Tricep Extensions (4 sets x 8-12 reps)"},
            {"day": "Tuesday", "routine": "Pull Day (Back, Biceps)", "details": "Pull-ups, Barbell Rows, Bicep Curls (4 sets x 8-12 reps)"},
            {"day": "Wednesday", "routine": "Rest", "details": "Active Recovery & Mobility"},
            {"day": "Thursday", "routine": "Leg Day (Quads, Hamstrings, Calves)", "details": "Squats, Romanian Deadlifts, Calf Raises (4 sets x 8-12 reps)"},
            {"day": "Friday", "routine": "Upper Body Strength", "details": "Incline Press, Lat Pulldown, Lateral Raises (3 sets x 10 reps)"},
            {"day": "Saturday", "routine": "Lower Body Hypertrophy", "details": "Leg Press, Leg Extensions, Hamstring Curls (3 sets x 12-15 reps)"},
            {"day": "Sunday", "routine": "Rest", "details": "Complete Rest"}
        ],
        "maintenance": [
            {"day": "Monday", "routine": "Full Body Strength", "details": "Squats, Pushups, Rows (3 sets x 10 reps)"},
            {"day": "Tuesday", "routine": "Cardio", "details": "30 mins moderate intensity jogging"},
            {"day": "Wednesday", "routine": "Core & Mobility", "details": "Planks, Crunches, Yoga flow"},
            {"day": "Thursday", "routine": "Full Body Strength", "details": "Deadlifts, Overhead Press, Pull-ups (3 sets x 10 reps)"},
            {"day": "Friday", "routine": "Cardio", "details": "30 mins cycling or swimming"},
            {"day": "Saturday", "routine": "Active Hobby", "details": "Play a sport, hike, or long walk"},
            {"day": "Sunday", "routine": "Rest", "details": "Rest and recover"}
        ]
    }

    return {
        "metrics": {
            "bmi": bmi,
            "bmr": bmr,
            "tdee": tdee,
            "target_calories": target_calories
        },
        "macros": {
            "protein": protein,
            "carbs": carbs,
            "fats": fats
        },
        "schedule": workout_plan.get(goal, workout_plan['maintenance'])
    }
