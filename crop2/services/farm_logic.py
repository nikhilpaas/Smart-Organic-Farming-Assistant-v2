from services.data_loader import load_data


def get_crops():
    return load_data('crops.json')


def get_soils():
    return load_data('soil.json')


def get_fertilizers():
    return load_data('fertilizers.json')


def get_pests():
    return load_data('pests.json')


def get_diseases():
    return load_data('diseases.json')


def get_compost_methods():
    return load_data('compost.json')


def get_companion_plants():
    return load_data('companion_plants.json')


def get_crop_calendar():
    return load_data('crop_calendar.json')


def get_rotation_plan():
    return load_data('crop_rotation.json')


def get_knowledge_items():
    return load_data('knowledge.json')


def crop_recommendations(form_data):
    crops = get_crops()
    soil_type = form_data.get('soil_type', 'Loamy Soil')
    ph = float(form_data.get('ph', 6.5))
    temp = float(form_data.get('temperature', 28))
    rainfall = float(form_data.get('rainfall', 700))
    water = form_data.get('water', 'Moderate')
    season = form_data.get('season', 'Kharif')
    category = form_data.get('category', 'Vegetable')
    goal = form_data.get('goal', 'High yield')

    recommendations = []
    for crop in crops:
        score = 0
        if soil_type in crop.get('soil_types', []):
            score += 30
        elif soil_type in ['Black Soil', 'Loamy Soil', 'Alluvial Soil'] and crop.get('category') in ['Cereal', 'Vegetable']:
            score += 15

        if crop.get('ph_min', 5.0) <= ph <= crop.get('ph_max', 7.5):
            score += 20
        else:
            score += 5

        if crop.get('water_requirement') == 'High' and water == 'High':
            score += 15
        elif crop.get('water_requirement') == 'Moderate' and water in ['Moderate', 'High']:
            score += 15
        elif crop.get('water_requirement') == 'Low' and water in ['Low', 'Moderate']:
            score += 12

        if season in crop.get('season', []):
            score += 15
        else:
            score += 5

        if temp >= 25 and temp <= 35:
            score += 15
        elif temp >= 18 and temp <= 40:
            score += 10

        if rainfall >= 600 and rainfall <= 1200:
            score += 10
        elif rainfall >= 300 and rainfall <= 1500:
            score += 7

        if crop.get('category') == category or category in crop.get('goal', []):
            score += 10

        recommendations.append({
            'name': crop['name'],
            'image': crop.get('image'),
            'score': min(100, score),
            'soil': ', '.join(crop.get('soil_types', [])),
            'temperature_range': f"{min(18, temp-5)}°C - {max(35, temp+5)}°C",
            'water_requirement': crop.get('water_requirement', 'Moderate'),
            'growth_days': crop.get('growth_days', 90),
            'season': ', '.join(crop.get('season', [])),
            'tips': crop.get('tips', 'Maintain healthy soil through compost and crop residue management.'),
            'goal': goal,
            'category': crop.get('category', 'Vegetable')
        })

    recommendations = sorted(recommendations, key=lambda item: item['score'], reverse=True)
    return recommendations[:5]


def analyze_soil(data):
    ph = float(data.get('ph', 6.5))
    nitrogen = float(data.get('nitrogen', 45))
    phosphorus = float(data.get('phosphorus', 25))
    potassium = float(data.get('potassium', 30))
    moisture = float(data.get('moisture', 50))
    organic_matter = float(data.get('organic_matter', 30))

    score = 0
    issues = []
    amendments = []

    if 6.0 <= ph <= 7.0:
        score += 20
    else:
        issues.append('pH outside preferred range')
        amendments.append('Apply compost and green manure to stabilize pH over time.')

    if nitrogen < 40:
        issues.append('Low nitrogen')
        amendments.append('Use compost, vermicompost, and legume-based green manure.')
    else:
        score += 20

    if phosphorus < 25:
        issues.append('Low phosphorus')
        amendments.append('Add bone meal or composted farmyard manure.')
    else:
        score += 20

    if potassium < 30:
        issues.append('Low potassium')
        amendments.append('Use natural potassium sources and maintain organic matter.')
    else:
        score += 20

    if moisture < 35:
        issues.append('Low moisture')
        amendments.append('Mulch the surface and improve water retention with compost.')
    else:
        score += 10

    if organic_matter < 35:
        issues.append('Low organic matter')
        amendments.append('Apply compost, farmyard manure, or mulching layers.')
    else:
        score += 10

    soil_health = 'Excellent' if score >= 85 else 'Good' if score >= 70 else 'Moderate' if score >= 50 else 'Needs attention'
    suitability = 'Ideal for most crops' if soil_health in ['Excellent', 'Good'] else 'Suitable with amendments' if soil_health == 'Moderate' else 'Improvement required before planting'
    nutrient_status = {
        'Nitrogen': 'Low' if nitrogen < 40 else 'Adequate',
        'Phosphorus': 'Low' if phosphorus < 25 else 'Adequate',
        'Potassium': 'Low' if potassium < 30 else 'Adequate',
        'Moisture': 'Low' if moisture < 35 else 'Adequate',
        'Organic Matter': 'Low' if organic_matter < 35 else 'Adequate'
    }

    return {
        'soil_health': soil_health,
        'score': score,
        'issues': issues or ['No major issues detected'],
        'amendments': amendments or ['Continue regular compost applications and field monitoring.'],
        'suitability': suitability,
        'nutrient_status': nutrient_status,
    }


def fertilizer_recommendations(crop, growth_stage, soil_type, soil_condition, farm_size, deficiency):
    fertilizers = get_fertilizers()
    matches = []
    for item in fertilizers:
        if item.get('crop').lower() == crop.lower() or crop.lower() in item.get('crop', '').lower():
            if item.get('soil_type') == soil_type or not item.get('soil_type'):
                matches.append(item)

    if not matches:
        matches = [
            {
                'fertilizer': 'Compost',
                'purpose': 'General soil enrichment and nutrient support',
                'benefits': ['Better soil structure', 'Micronutrient support', 'Improved water retention'],
                'application': f'Apply approximately {max(0.5, float(farm_size) * 2)} kg per 100 sq. ft. as a top dressing or soil amendment.',
                'when_to_apply': growth_stage,
                'method': 'Mix lightly with the topsoil around plants',
                'precautions': 'Use mature compost only.'
            }
        ]

    for item in matches:
        item['application'] = f"Apply approximately {float(farm_size) * 1.5:.1f} kg per 100 sq. ft. on a measured organic basis for a {farm_size}-acre plot."
        item['purpose'] = item.get('purpose', 'Nutrient support')
        item['benefits'] = item.get('benefits', ['Soil improvement'])
    return matches[:3]


def irrigation_advice(crop, soil_type, moisture, temperature, rain_forecast, growth_stage):
    moisture = float(moisture)
    temp = float(temperature)
    rain = float(rain_forecast)

    if rain >= 60:
        return {
            'recommendation': 'Low irrigation need',
            'priority': 'Low',
            'explanation': 'Rain is expected, so irrigation may be unnecessary if soil moisture is already adequate.'
        }

    if moisture < 30 or temp > 32:
        return {
            'recommendation': 'High irrigation need',
            'priority': 'High',
            'explanation': 'Dry soil and hot conditions suggest early irrigation with careful monitoring.'
        }

    if moisture <= 50:
        return {
            'recommendation': 'Moderate irrigation need',
            'priority': 'Medium',
            'explanation': 'Check soil moisture before the next watering cycle and prioritize early morning irrigation.'
        }

    return {
        'recommendation': 'Low irrigation need',
        'priority': 'Low',
        'explanation': 'Soil moisture is sufficient for the current growth stage, with no urgent irrigation required.'
    }


def rotation_plan(current_crop, farm_type, soil_type):
    plans = get_rotation_plan()
    match = next((item for item in plans if item['current_crop'] == current_crop), plans[0])
    return match


def ai_answer(question):
    q = question.lower()
    if 'fertilizer' in q and 'tomato' in q:
        return "For tomatoes, use compost or vermicompost in early growth and a balanced organic side dressing during flowering. Maintain moisture and avoid waterlogging."
    if 'yellow' in q or 'yellowing' in q:
        return "Yellowing leaves can result from nitrogen deficiency, poor drainage, or stress. Check soil moisture, pH, and apply compost or green manure as appropriate."
    if 'water' in q or 'irrigate' in q:
        return "Water early in the morning, and only irrigate when soil moisture is low or rain is not expected. Soil moisture checks help avoid overwatering."
    if 'black soil' in q:
        return "Black soil is generally fertile and useful for cotton, wheat, maize, and soybean. Add compost routinely to maintain structure and microbial activity."
    if 'vermicompost' in q:
        return "Vermicompost is made by feeding compostable organic material to earthworms in a shaded, moist container. Harvest the mature castings when the pile is dark, crumbly, and earthy-smelling."
    if 'aphid' in q:
        return "For aphids, use neem spray, remove heavily infested shoots, and maintain healthy plant growth to reduce pest pressure."
    if 'grow' in q and 'soil' in q:
        return "For black soil, crops like wheat, soybean, maize, and cotton are generally well suited. Soil tests and crop rotation help maintain fertility."
    if 'compost' in q:
        return "A good compost pile should alternate wet green materials with dry brown materials, stay moist, and be turned regularly. Mature compost should be dark and crumbly."
    return "This knowledge base suggests checking crop health, soil moisture, and organic amendments first. Healthy soil, clean fields, and crop rotation are key organic strategies."


def weather_data():
    return [
        {'day': 'Mon', 'temp': 29, 'condition': 'Sunny', 'rain': 12, 'image': 'https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=900&q=80'},
        {'day': 'Tue', 'temp': 31, 'condition': 'Cloudy', 'rain': 25, 'image': 'https://images.unsplash.com/photo-1504593811423-6dd665756598?auto=format&fit=crop&w=900&q=80'},
        {'day': 'Wed', 'temp': 27, 'condition': 'Rain', 'rain': 68, 'image': 'https://images.unsplash.com/photo-1501630834273-4b5604d2ee31?auto=format&fit=crop&w=900&q=80'},
        {'day': 'Thu', 'temp': 26, 'condition': 'Heavy Rain', 'rain': 81, 'image': 'https://images.unsplash.com/photo-1500375592092-40eb2168fd21?auto=format&fit=crop&w=900&q=80'},
        {'day': 'Fri', 'temp': 30, 'condition': 'Sunny', 'rain': 18, 'image': 'https://images.unsplash.com/photo-1493246507139-91e8fad9978e?auto=format&fit=crop&w=900&q=80'},
        {'day': 'Sat', 'temp': 32, 'condition': 'Heatwave', 'rain': 8, 'image': 'https://images.unsplash.com/photo-1500382017468-9049fed747ef?auto=format&fit=crop&w=900&q=80'},
    ]


def get_alerts():
    return [
        {'type': 'Rain', 'message': 'Heavy rain expected tomorrow; consider postponing irrigation if soil is already moist.', 'level': 'info'},
        {'type': 'Pest Risk', 'message': 'Warm and humid weather may increase aphid or whitefly pressure on tender crops.', 'level': 'warning'},
        {'type': 'Fertilization', 'message': 'Upcoming crop stage is suitable for compost or organic fertilizer side dressing.', 'level': 'success'},
        {'type': 'Irrigation', 'message': 'Dry midday conditions may require early morning watering for vegetables.', 'level': 'warning'}
    ]
