# model.py - The brain that predicts student performance

import random

def predict_student(data):
    """
    Takes student info, returns a score (0-100) and what to do about it.
    Super simple math - no fancy libraries needed!
    """

    # Grab all the inputs (use 0 if missing)
    attendance     = float(data.get("attendance", 0))       # 0-100%
    homework       = float(data.get("homework", 0))         # 0-100%
    test_scores    = float(data.get("test_scores", 0))      # 0-100
    participation  = float(data.get("participation", 0))    # 0-10
    sleep_hours    = float(data.get("sleep_hours", 0))      # hours per night
    study_hours    = float(data.get("study_hours", 0))      # hours per week
    absences       = float(data.get("absences", 0))         # days missed

    # --- Simple weighted score (like a recipe!) ---
    score = (
        test_scores    * 0.35 +   # tests matter most
        homework       * 0.25 +   # homework is important
        attendance     * 0.20 +   # showing up counts
        participation  * 10 * 0.10 +  # convert 0-10 to 0-100
        min(sleep_hours / 9 * 100, 100) * 0.05 +   # sleep helps
        min(study_hours / 20 * 100, 100) * 0.05    # studying helps
    )

    # Penalty for too many absences
    score -= absences * 1.5
    score = max(0, min(100, score))  # keep between 0 and 100

    # --- Figure out the grade level ---
    if score >= 85:
        grade = "Excellent"
        emoji = "🌟"
        color = "excellent"
    elif score >= 70:
        grade = "Good"
        emoji = "😊"
        color = "good"
    elif score >= 55:
        grade = "Average"
        emoji = "😐"
        color = "average"
    else:
        grade = "Needs Help"
        emoji = "⚠️"
        color = "poor"

    # --- Suggest interventions based on weak spots ---
    interventions = []

    if attendance < 75:
        interventions.append("📅 Attendance is very low — set daily reminders and check for barriers to coming to school.")
    if homework < 60:
        interventions.append("📚 Homework completion is poor — try a daily homework schedule and ask for help when stuck.")
    if test_scores < 60:
        interventions.append("📝 Test scores need improvement — consider extra tutoring or practice tests.")
    if participation < 5:
        interventions.append("🙋 Low class participation — encourage asking questions and joining group discussions.")
    if sleep_hours < 7:
        interventions.append("😴 Not enough sleep — aim for 8-9 hours; set a fixed bedtime.")
    if study_hours < 5:
        interventions.append("⏰ Study time is too low — try studying at least 1 hour daily.")
    if absences > 10:
        interventions.append("🏫 Too many absences — speak with a counselor to address the root cause.")

    if not interventions:
        interventions.append("✅ Great job! Keep up the good work and stay consistent.")

    return {
        "score": round(score, 1),
        "grade": grade,
        "emoji": emoji,
        "color": color,
        "interventions": interventions
    }
