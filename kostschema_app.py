import streamlit as st
import random

# ----------------------------
# Måltider (genereras)
# ----------------------------
meals = []
diet_types = ["standard", "lchf", "keto", "carnivore", "paleo", "mediterranean"]
goals = ["cut", "bulk", "maintain"]
cost_types = ["meat", "vegetarian", "vegan"]

main_ingredients = {
    "standard": ["Kyckling", "Ris", "Grönsaker", "Bönor", "Ägg", "Lax"],
    "lchf": ["Lax", "Ägg", "Ost", "Köttfärs", "Avokado", "Kyckling"],
    "keto": ["Smörstekt lax", "Äggmuffins", "Ostomelett", "Fet yoghurt", "Köttbullar"],
    "carnivore": ["Ribeye", "Kycklinglår", "Ägg", "Laxfilé", "Entrecote", "Nötfärs"],
    "paleo": ["Sötpotatis", "Kyckling", "Grönsaker", "Bär", "Nötter", "Lax"],
    "mediterranean": ["Olivolja", "Fisk", "Grönsaker", "Fullkornsbröd", "Fetaost", "Kikärtor"]
}
side_dishes = ["sallad", "wok", "gryta", "i ugn", "med avokado", "med nötter", "med spenat", "med tomat", "med ost", "med örter"]

for diet in diet_types:
    for _ in range(30):
        meals.append({
            "name": f"{random.choice(main_ingredients[diet])} {random.choice(side_dishes)}",
            "calories": random.randint(400, 700),
            "protein": random.randint(20, 50),
            "goal": random.choice(goals),
            "type": random.choice(cost_types),
            "diet": diet
        })

exercises = {
    "cut": ["HIIT 20 min", "Cardio 30 min", "Kroppsviktsträning 40 min"],
    "bulk": ["Styrka: Bröst/Triceps", "Styrka: Rygg/Biceps", "Styrka: Ben/Core"],
    "maintain": ["Yoga 30 min", "Simning 40 min", "Cykel + Styrka 45 min"]
}

activity_levels = {
    "Låg (ingen träning)": 1.2,
    "Medel (träning 3-4 dagar)": 1.55,
    "Hög (träning 6+ dagar)": 1.9
}

# ----------------------------
# Funktioner
# ----------------------------

def calculate_bmr(weight, height, age, gender):
    return 10 * weight + 6.25 * height - 5 * age + (5 if gender.lower() == "man" else -161)

def calculate_tdee(bmr, multiplier, goal):
    if goal == "cut":
        return bmr * multiplier - 500
    elif goal == "bulk":
        return bmr * multiplier + 500
    return bmr * multiplier

def filter_meals(goal, cost_type, diet):
    return [
        m for m in meals
        if m["goal"] == goal and
           (cost_type == "all" or m["type"] == cost_type) and
           (diet == "all" or m["diet"] == diet)
    ]

def generate_day_plan(goal, cost_type, diet):
    options = filter_meals(goal, cost_type, diet)
    if len(options) < 3:
        return None, 0, 0, "❌ För få måltider!"
    chosen = random.sample(options, 3)
    total_cals = sum(m["calories"] for m in chosen)
    total_prot = sum(m["protein"] for m in chosen)
    exercise = random.choice(exercises[goal])
    return chosen, total_cals, total_prot, exercise

# ----------------------------
# Streamlit GUI
# ----------------------------

st.set_page_config(page_title="Kostschema Generator", layout="wide")
st.title("🥗 Kostschema med Dietval")

st.sidebar.header("📋 Ditt mål & inställningar")

weight = st.sidebar.number_input("Vikt (kg)", min_value=30, max_value=200, value=75)
height = st.sidebar.number_input("Längd (cm)", min_value=130, max_value=220, value=175)
age = st.sidebar.number_input("Ålder", min_value=10, max_value=100, value=30)
gender = st.sidebar.selectbox("Kön", ["Man", "Kvinna"])
goal = st.sidebar.selectbox("Mål", goals)
activity = st.sidebar.selectbox("Aktivitetsnivå", list(activity_levels.keys()))
cost_type = st.sidebar.selectbox("Kosttyp", ["all"] + cost_types)
diet = st.sidebar.selectbox("Diettyp", ["all"] + diet_types)

if st.sidebar.button("✅ Generera schema"):
    bmr = calculate_bmr(weight, height, age, gender)
    tdee = int(calculate_tdee(bmr, activity_levels[activity], goal))
    st.subheader(f"🔥 Ditt dagliga kaloribehov: {tdee} kcal")

    for day in range(1, 31):
        st.markdown(f"### 📅 Dag {day}")
        meals_today, total_cals, total_prot, exercise = generate_day_plan(goal, cost_type, diet)
        if not meals_today:
            st.warning(exercise)
            continue
        for meal in meals_today:
            st.write(f"🍽️ {meal['name']} – {meal['calories']} kcal, {meal['protein']}g protein")
        st.success(f"Totalt: {total_cals} kcal, {total_prot}g protein")
        st.info(f"🏋️ Rekommenderad träning: {exercise}")
        st.divider()
