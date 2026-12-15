from flask import Flask, render_template, request, redirect, url_for
from services.farm_logic import (
    crop_recommendations, analyze_soil, fertilizer_recommendations,
    irrigation_advice, rotation_plan, ai_answer, get_alerts,
    weather_data, get_crops, get_soils, get_pests, get_diseases,
    get_compost_methods, get_companion_plants, get_crop_calendar,
    get_knowledge_items, get_fertilizers
)

app = Flask(__name__)
app.config.from_object('config.Config')


@app.route('/')
def home():
    crops = get_crops()[:6]
    soils = get_soils()[:6]
    alerts = get_alerts()
    return render_template('index.html', crops=crops, soils=soils, alerts=alerts)


@app.route('/dashboard')
def dashboard():
    weather = weather_data()
    alerts = get_alerts()
    return render_template('dashboard.html', weather=weather, alerts=alerts)


@app.route('/crop-advisor', methods=['GET', 'POST'])
def crop_advisor():
    recommendations = []
    crops = get_crops()
    if request.method == 'POST':
        recommendations = crop_recommendations(request.form)
    return render_template('crop_advisor.html', crops=crops, recommendations=recommendations)


@app.route('/soil-analyzer', methods=['GET', 'POST'])
def soil_analyzer():
    result = None
    if request.method == 'POST':
        result = analyze_soil(request.form)
    soils = get_soils()
    return render_template('soil_analyzer.html', soils=soils, result=result)


@app.route('/fertilizer', methods=['GET', 'POST'])
def fertilizer():
    recommendations = []
    if request.method == 'POST':
        recommendations = fertilizer_recommendations(
            request.form.get('crop', 'Tomato'),
            request.form.get('growth_stage', 'Vegetative'),
            request.form.get('soil_type', 'Loamy Soil'),
            request.form.get('soil_condition', 'Low nitrogen'),
            request.form.get('farm_size', '1'),
            request.form.get('deficiency', 'Nitrogen')
        )
    crops = get_crops()
    return render_template('fertilizer.html', crops=crops, recommendations=recommendations)


@app.route('/compost')
def compost():
    methods = get_compost_methods()
    return render_template('compost.html', methods=methods)


@app.route('/pest-assistant', methods=['GET', 'POST'])
def pest_assistant():
    pests = get_pests()
    selected = None
    crop = request.form.get('crop') if request.method == 'POST' else None
    pest_name = request.form.get('pest') if request.method == 'POST' else None
    if pest_name:
        selected = next((p for p in pests if p['name'].lower() == pest_name.lower()), None)
    return render_template('pest_assistant.html', pests=pests, selected=selected, crop=crop)


@app.route('/disease-assistant')
def disease_assistant():
    diseases = get_diseases()
    return render_template('disease_assistant.html', diseases=diseases)


@app.route('/weather')
def weather():
    forecast = weather_data()
    return render_template('weather.html', forecast=forecast)


@app.route('/irrigation', methods=['GET', 'POST'])
def irrigation():
    advice = None
    if request.method == 'POST':
        advice = irrigation_advice(
            request.form.get('crop', 'Tomato'),
            request.form.get('soil_type', 'Loamy Soil'),
            request.form.get('moisture', '50'),
            request.form.get('temperature', '30'),
            request.form.get('rain_forecast', '20'),
            request.form.get('growth_stage', 'Vegetative')
        )
    crops = get_crops()
    return render_template('irrigation.html', crops=crops, advice=advice)


@app.route('/crop-calendar')
def crop_calendar():
    calendar = get_crop_calendar()
    return render_template('crop_calendar.html', calendar=calendar)


@app.route('/crop-rotation')
def crop_rotation():
    plans = get_companion_plants()
    rotation = rotation_plan('Tomato', 'Vegetable farm', 'Black Soil')
    return render_template('crop_rotation.html', rotation=rotation, companions=plans)


@app.route('/ai-assistant', methods=['GET', 'POST'])
def ai_assistant():
    answer = None
    question = request.form.get('question', '') if request.method == 'POST' else ''
    if question:
        answer = ai_answer(question)
    return render_template('ai_assistant.html', answer=answer, question=question)


@app.route('/knowledge-hub')
def knowledge_hub():
    items = get_knowledge_items()
    return render_template('knowledge_hub.html', items=items)


@app.route('/library')
def library():
    crops = get_crops()
    soils = get_soils()
    pests = get_pests()
    diseases = get_diseases()
    return render_template('library.html', crops=crops, soils=soils, pests=pests, diseases=diseases)


if __name__ == '__main__':
    app.run(debug=True)
