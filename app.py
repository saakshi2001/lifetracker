import json
import os
from datetime import date, datetime, timedelta

import streamlit as st

DATA_PATH = "tracker_data.json"

MEAL_SUGGESTIONS = {
    "Breakfast": [
        {
            "name": "Masala omelette with whole wheat toast",
            "macros": "Protein 22g, Carbs 35g, Fat 14g",
            "link": "https://www.youtube.com/watch?v=2wnf9H_W9sI"
        },
        {
            "name": "Greek yogurt bowl with oats, nuts, and berries",
            "macros": "Protein 18g, Carbs 40g, Fat 12g",
            "link": "https://www.youtube.com/watch?v=kxdKZVa_pk8"
        }
    ],
    "Lunch": [
        {
            "name": "Chicken curry with brown rice and veggies",
            "macros": "Protein 30g, Carbs 50g, Fat 18g",
            "link": "https://www.youtube.com/watch?v=4M-9ohhFM70"
        },
        {
            "name": "Grilled fish with quinoa salad",
            "macros": "Protein 28g, Carbs 32g, Fat 16g",
            "link": "https://www.youtube.com/watch?v=3z1kOnOdkS8"
        }
    ],
    "Dinner": [
        {
            "name": "Tandoori chicken with steamed veggies",
            "macros": "Protein 34g, Carbs 20g, Fat 15g",
            "link": "https://www.youtube.com/watch?v=8n4zjxof0v0"
        },
        {
            "name": "Egg fried rice with extra vegetables",
            "macros": "Protein 24g, Carbs 45g, Fat 14g",
            "link": "https://www.youtube.com/watch?v=xQyzO18Nv4Q"
        }
    ]
}

WORKOUT_RECOS = [
    {
        "name": "Kaleigh Cohen Strength Follow-along",
        "type": "Strength",
        "link": "https://www.youtube.com/watch?v=nkQfFYsi1mY"
    },
    {
        "name": "AJ Dance Fit Cardio",
        "type": "Cardio",
        "link": "https://www.youtube.com/watch?v=8xV1Yg4nSfc"
    },
    {
        "name": "Emi Wong Full Body Sculpt",
        "type": "Bodyweight",
        "link": "https://www.youtube.com/watch?v=2vF30i4YzX8"
    },
    {
        "name": "April Han HIIT Workout",
        "type": "Cardio",
        "link": "https://www.youtube.com/watch?v=0Tq04cHuWAI"
    },
    {
        "name": "Pamela Reif Core & Sculpt",
        "type": "Strength",
        "link": "https://www.youtube.com/watch?v=zi2e5CGN3Ag"
    },
    {
        "name": "Blogilates Bodyweight Workout",
        "type": "Strength",
        "link": "https://www.youtube.com/watch?v=HhyI5XHq8HY"
    }
]

DEFAULT_SCHEDULE = [
    {"time": "07:00", "task": "Wake up and measure weight", "key": "wake_up"},
    {"time": "07:30", "task": "Get out of bed and stretch", "key": "out_of_bed"},
    {"time": "08:00", "task": "Eat 2 biscuits and hydrate", "key": "biscuits"},
    {"time": "08:30", "task": "Strength workout + facial exercises", "key": "strength_workout"},
    {"time": "09:30", "task": "Breakfast with macros", "key": "breakfast"},
    {"time": "10:30", "task": "LeetCode question 1", "key": "leetcode_1"},
    {"time": "11:30", "task": "Apply to 5 companies", "key": "applications_1"},
    {"time": "12:30", "task": "Shower and freshen up", "key": "shower"},
    {"time": "13:00", "task": "Lunch with protein + fibre", "key": "lunch"},
    {"time": "13:45", "task": "Nap 30-45 mins", "key": "nap"},
    {"time": "15:00", "task": "LeetCode question 2", "key": "leetcode_2"},
    {"time": "15:45", "task": "Apply to 5 companies", "key": "applications_2"},
    {"time": "16:30", "task": "Cardio workout + facial exercises", "key": "cardio_workout"},
    {"time": "17:30", "task": "AI/ML roadmap or white paper", "key": "learning"},
    {"time": "19:00", "task": "Dinner with balanced macros", "key": "dinner"},
    {"time": "20:00", "task": "10k steps / walk outside / calls with family", "key": "activity"},
    {"time": "21:00", "task": "Review next day workout video", "key": "next_day_review"}
]

PERIOD_DIET = [
    "Hydrating soup with ginger and turmeric",
    "Oats porridge with banana and flax seeds",
    "Lentil dal with brown rice and spinach",
    "Chicken stew with vegetables",
    "Yogurt with nuts and berries"
]

FOOD_DATABASE = {
    "Boiled egg (50g)": {"calories": 78, "protein": 6, "carbs": 0.6, "fat": 5},
    "Grilled chicken breast (100g)": {"calories": 165, "protein": 31, "carbs": 0, "fat": 3.6},
    "Paneer (100g)": {"calories": 265, "protein": 18, "carbs": 6, "fat": 20},
    "Brown rice cooked (100g)": {"calories": 111, "protein": 2.6, "carbs": 23, "fat": 0.9},
    "Oats cooked (100g)": {"calories": 71, "protein": 2.5, "carbs": 12, "fat": 1.4},
    "Whole wheat roti (40g)": {"calories": 120, "protein": 4, "carbs": 20, "fat": 2},
    "Greek yogurt (100g)": {"calories": 59, "protein": 10, "carbs": 3.6, "fat": 0.4},
    "Banana (100g)": {"calories": 89, "protein": 1.1, "carbs": 23, "fat": 0.3},
    "Mixed vegetables cooked (100g)": {"calories": 50, "protein": 2, "carbs": 10, "fat": 0.5},
    "Chana dal cooked (100g)": {"calories": 164, "protein": 9, "carbs": 27, "fat": 2.6},
    "Almonds (15g)": {"calories": 87, "protein": 3.2, "carbs": 3.2, "fat": 7.5},
    "Fish fillet (100g)": {"calories": 124, "protein": 20, "carbs": 0, "fat": 4.5}
}


@st.cache_data
def load_data():
    if os.path.exists(DATA_PATH):
        with open(DATA_PATH, "r") as f:
            return json.load(f)
    return {"records": {}, "settings": {}}


def save_data(data):
    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=2)


def calculate_bmr(weight_kg, height_cm=165, age=22, gender="female"):
    if gender.lower() == "male":
        return 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    return 10 * weight_kg + 6.25 * height_cm - 5 * age - 161


def calorie_target(weight_kg, target_weight, target_date):
    today = date.today()
    days = max((target_date - today).days, 1)
    kcal_per_kg = 7700
    total_change = (target_weight - weight_kg) * kcal_per_kg
    daily_change = total_change / days
    maintenance = calculate_bmr(weight_kg) * 1.4
    return int(maintenance + daily_change)


def macro_breakdown(calories):
    protein_cal = calories * 0.30
    fat_cal = calories * 0.25
    carb_cal = calories * 0.45
    return {
        "protein_g": int(protein_cal / 4),
        "fat_g": int(fat_cal / 9),
        "carb_g": int(carb_cal / 4)
    }


def get_next_workout(day_index):
    return WORKOUT_RECOS[day_index % len(WORKOUT_RECOS)]


def create_record(date_key, defaults=None):
    return {**defaults} if defaults else {}


def parse_date(value, default=None):
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value)
        except ValueError:
            return default
    return default


def scale_macros(food_data, qty_g):
    factor = qty_g / 100
    return {
        "calories": round(food_data["calories"] * factor),
        "protein": round(food_data["protein"] * factor, 1),
        "carbs": round(food_data["carbs"] * factor, 1),
        "fat": round(food_data["fat"] * factor, 1)
    }


def get_meal_entries(meal_name, record, date_key, max_items=4):
    meal_key = f"{meal_name.lower()}_items"
    entries = record.get(meal_key, [{} for _ in range(max_items)])
    updated = []
    total = {"calories": 0, "protein": 0, "carbs": 0, "fat": 0}

    st.subheader(meal_name)
    for idx in range(max_items):
        row_key = f"{meal_key}_{idx}_{date_key}"
        cols = st.columns([2, 1, 1, 1, 1, 1])
        food_choice = cols[0].selectbox(
            f"Item {idx + 1}",
            options=["None", "Custom"] + list(FOOD_DATABASE.keys()),
            index=(list(FOOD_DATABASE.keys()).index(entries[idx].get("food", "")) + 2
                   if entries[idx].get("food") in FOOD_DATABASE else 0),
            key=f"{row_key}_food"
        )

        qty = cols[1].number_input(
            "Qty (g)",
            min_value=0,
            max_value=1000,
            value=int(entries[idx].get("qty_g", 0)),
            step=10,
            key=f"{row_key}_qty"
        )

        if food_choice == "Custom":
            name = cols[0].text_input("Custom food", value=entries[idx].get("food", ""), key=f"{row_key}_custom")
            calories = cols[2].number_input("Calories", min_value=0, max_value=2000, value=int(entries[idx].get("calories", 0)), step=1, key=f"{row_key}_cal")
            protein = cols[3].number_input("Protein", min_value=0.0, max_value=200.0, value=float(entries[idx].get("protein", 0)), step=0.5, key=f"{row_key}_prot")
            carbs = cols[4].number_input("Carbs", min_value=0.0, max_value=200.0, value=float(entries[idx].get("carbs", 0)), step=0.5, key=f"{row_key}_carb")
            fat = cols[5].number_input("Fat", min_value=0.0, max_value=200.0, value=float(entries[idx].get("fat", 0)), step=0.5, key=f"{row_key}_fat")
            entry = {
                "food": name,
                "qty_g": qty,
                "calories": calories,
                "protein": protein,
                "carbs": carbs,
                "fat": fat
            }
        elif food_choice == "None":
            entry = {"food": "", "qty_g": 0, "calories": 0, "protein": 0, "carbs": 0, "fat": 0}
        else:
            base = FOOD_DATABASE[food_choice]
            macros = scale_macros(base, qty_g=qty)
            entry = {
                "food": food_choice,
                "qty_g": qty,
                "calories": macros["calories"],
                "protein": macros["protein"],
                "carbs": macros["carbs"],
                "fat": macros["fat"]
            }

        updated.append(entry)
        total["calories"] += entry["calories"]
        total["protein"] += entry["protein"]
        total["carbs"] += entry["carbs"]
        total["fat"] += entry["fat"]

    st.write(f"**{meal_name} totals:** {total['calories']} kcal, {round(total['protein'],1)}g protein, {round(total['carbs'],1)}g carbs, {round(total['fat'],1)}g fat")
    record[meal_key] = updated
    return total


def main():
    st.set_page_config(page_title="LifeTracker", layout="wide")
    st.title("LifeTracker: Daily Schedule & Wellness Hub")

    data = load_data()
    settings = data.get("settings", {})
    records = data.get("records", {})

    with st.sidebar:
        st.header("Your Daily Setup")
        selected_date = st.date_input("Date", value=date.today())
        date_key = selected_date.isoformat()

        st.subheader("Body & goals")
        weight = st.number_input("Current weight (kg)", min_value=30.0, max_value=200.0, value=settings.get("weight", 60.0), step=0.5)
        target_weight = st.number_input("Target weight (kg)", min_value=30.0, max_value=200.0, value=settings.get("target_weight", 58.0), step=0.5)
        target_date_value = parse_date(settings.get("target_date"), default=(date.today() + timedelta(days=30)))
        target_date = st.date_input("Target date", value=target_date_value)
        gender = st.selectbox("Gender", ["female", "male"], index=0 if settings.get("gender", "female") == "female" else 1)
        age = st.number_input("Age", min_value=15, max_value=80, value=settings.get("age", 22), step=1)

        st.subheader("Cycle & period")
        period_logged = st.checkbox("Today is period day", value=records.get(date_key, {}).get("period_day", False))
        if period_logged:
            st.write("Period diet reminders enabled")

        st.markdown("---")
        st.subheader("Notes")
        st.text_area("Quick note", value=records.get(date_key, {}).get("note", ""), height=120, key="note_text")

    recommended_calories = calorie_target(weight, target_weight, target_date)
    macros = macro_breakdown(recommended_calories)
    st.markdown(f"## Daily health targets for {selected_date.strftime('%A, %b %d')}")
    col1, col2, col3 = st.columns(3)
    col1.metric("Calories", f"{recommended_calories} kcal")
    col2.metric("Protein", f"{macros['protein_g']} g")
    col3.metric("Carbs/Fat", f"{macros['carb_g']} g / {macros['fat_g']} g")

    st.info("Measure yourself every morning and update the weight field before checking off tasks.")

    record = records.get(date_key, create_record(date_key, {
        "weight": weight,
        "target_weight": target_weight,
        "target_date": target_date.isoformat(),
        "gender": gender,
        "age": age,
        "period_day": period_logged,
        "tasks": {},
        "water_ml": records.get(date_key, {}).get("water_ml", 0),
        "steps": records.get(date_key, {}).get("steps", 0),
        "applications": records.get(date_key, {}).get("applications", 0),
        "leetcode": records.get(date_key, {}).get("leetcode", 0)
    }))

    record["weight"] = weight
    record["target_weight"] = target_weight
    record["target_date"] = target_date.isoformat()
    record["gender"] = gender
    record["age"] = age
    record["period_day"] = period_logged
    record["note"] = st.session_state.get("note_text", record.get("note", ""))

    if "tasks" not in record:
        record["tasks"] = {}

    st.markdown("## Revised daily flow")
    for item in DEFAULT_SCHEDULE:
        checked = st.checkbox(f"{item['time']} — {item['task']}", value=record["tasks"].get(item["key"], False), key=f"task_{item['key']}__{date_key}")
        record["tasks"][item["key"]] = checked

    st.markdown("---")
    st.header("Meals, macros, and meal prep")

    breakfast_total = get_meal_entries("Breakfast", record, date_key)
    lunch_total = get_meal_entries("Lunch", record, date_key)
    dinner_total = get_meal_entries("Dinner", record, date_key)
    snack_total = get_meal_entries("Snack", record, date_key)

    total_calories = breakfast_total["calories"] + lunch_total["calories"] + dinner_total["calories"] + snack_total["calories"]
    total_protein = breakfast_total["protein"] + lunch_total["protein"] + dinner_total["protein"] + snack_total["protein"]
    total_carbs = breakfast_total["carbs"] + lunch_total["carbs"] + dinner_total["carbs"] + snack_total["carbs"]
    total_fat = breakfast_total["fat"] + lunch_total["fat"] + dinner_total["fat"] + snack_total["fat"]

    st.write(f"**Daily meal totals:** {total_calories} kcal, {round(total_protein,1)}g protein, {round(total_carbs,1)}g carbs, {round(total_fat,1)}g fat")

    st.markdown("### Meal prep and cooking guides")
    for meal_name, options in MEAL_SUGGESTIONS.items():
        st.write(f"**{meal_name} idea:**")
        selected = options[0]
        st.write(f"- {selected['name']} — {selected['macros']}")
        st.write(f"  [Watch meal prep video]({selected['link']})")

    water_ml = st.slider("Water consumed today (ml)", 0, 4000, int(record.get("water_ml", 0)), step=250, key=f"water_{date_key}")
    steps = st.number_input("Steps today", min_value=0, max_value=20000, value=int(record.get("steps", 0)), step=100, key=f"steps_{date_key}")
    screen_time = st.number_input("Phone screen time today (minutes)", min_value=0, max_value=480, value=records.get(date_key, {}).get("screen_time", 120), step=5, key=f"screen_{date_key}")
    record["water_ml"] = water_ml
    record["steps"] = steps
    record["screen_time"] = screen_time

    st.markdown("---")
    st.header("Workout plan and follow-along videos")
    st.write("You have 5-pound dumbbells. Use bodyweight and dumbbell variations for strength." )
    st.write("Recommended follow-along creators: Kaleigh Cohen, AJ Dance Fit, Emi Wong, April Han, Blogilates, Pamela Reif, MadFit.")
    next_workout = get_next_workout((selected_date - date.today()).days)
    st.success(f"Tomorrow's recommended workout: {next_workout['name']} ({next_workout['type']})")
    st.write(f"[Watch it before sleep]({next_workout['link']})")

    st.markdown("## Study, jobs, and life goals")
    leetcode_done = st.number_input("LeetCode questions done", min_value=0, max_value=10, value=int(record.get("leetcode", 0)), step=1, key=f"leetcode_{date_key}")
    apps_done = st.number_input("Job applications completed", min_value=0, max_value=20, value=int(record.get("applications", 0)), step=1, key=f"apps_{date_key}")
    record["leetcode"] = leetcode_done
    record["applications"] = apps_done

    st.markdown("### Focus blocks")
    st.checkbox("Complete AI/ML roadmap session", value=record.get("learn_ai_ml", False), key=f"learn_ai_ml_{date_key}")
    st.checkbox("Work on white paper / research writing", value=record.get("white_paper", False), key=f"white_paper_{date_key}")
    st.checkbox("Practice DSA or system design", value=record.get("dsa_sd", False), key=f"dsa_sd_{date_key}")

    st.markdown("---")
    st.header("Menstrual and period support")
    if period_logged:
        st.warning("Period day adjustments: focus on light movement, gentle stretching, warm meals, and extra hydration.")
        for diet in PERIOD_DIET:
            st.write(f"- {diet}")
        st.write("Adjust workouts to lower intensity and prioritize rest or restorative yoga.")

    st.markdown("---")
    st.header("Progress summary")
    completed_tasks = sum(1 for val in record["tasks"].values() if val)
    total_tasks = len(DEFAULT_SCHEDULE)
    st.progress(min(completed_tasks / total_tasks, 1.0))
    st.write(f"{completed_tasks} of {total_tasks} scheduled tasks complete")

    if st.button("Save today’s progress"):
        records[date_key] = record
        data["records"] = records
        data["settings"] = {
            "weight": weight,
            "target_weight": target_weight,
            "target_date": target_date.isoformat(),
            "gender": gender,
            "age": age
        }
        save_data(data)
        st.success("Saved your progress for today.")

    st.markdown("---")
    st.header("History and past data")
    if records:
        recent = sorted(records.items(), reverse=True)[:7]
        for day, entry in recent:
            st.write(f"**{day}** — weight: {entry.get('weight')} kg, steps: {entry.get('steps')} , leetcode: {entry.get('leetcode')}, apps: {entry.get('applications')}")
            st.write(f"Note: {entry.get('note', '')}")
    else:
        st.write("No records saved yet. Save today’s progress to start tracking history.")

    st.markdown("---")
    st.header("Extra features")
    st.write("- Habit streak tracker can be added next: water, workouts, study, job applications.")
    st.write("- Add reminders for calls, walk breaks, and screen breaks.")
    st.write("- Store meal macros for each meal and auto-calculate daily totals.")


if __name__ == "__main__":
    main()
