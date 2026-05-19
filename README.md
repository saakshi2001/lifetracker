# LifeTracker

A local Python-based daily schedule and wellness tracker built with Streamlit.

## Features

- Daily flow planner with time-based tasks
- Weight tracking and target calorie calculation
- Workout recommendations and follow-along video links
- Meal suggestions with macros and video recipes
- Study tasks, job application tracking, and AI/ML progress
- Water, steps, screen time tracking
- Menstrual cycle support and period diet tips
- Save daily progress locally in `tracker_data.json`
- View recent history and notes

## Run locally

1. Create a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app.py
   ```

## Notes

- The app stores data locally in `tracker_data.json`.
- Use the sidebar to update your current weight, target weight, and period day.
- The app recommends workouts and meal prep videos based on your daily plan.

## Next improvements

- Add detailed macro logging per meal
- Add reminders and calendar alerts
- Add streak tracking and achievement badges
- Add more customization for your study and job application goals
