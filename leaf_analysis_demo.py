#!/usr/bin/env python3
"""
Leaf Image Analysis Demo
Simulates uploading different leaf images and shows analysis reports
"""
import json
import hashlib

def predict_disease_from_image(filename: str) -> dict:
    """Mock disease prediction from image filename."""
    h = hashlib.md5(filename.encode()).hexdigest()
    val = int(h[:8], 16) % 1000 / 1000.0
    diseases = [
        {"name": "blight", "severity": "high"},
        {"name": "rust", "severity": "medium"},
        {"name": "mildew", "severity": "medium"},
        {"name": "spot", "severity": "low"},
        {"name": "healthy", "severity": "none"}
    ]
    disease = diseases[int(h[8:10], 16) % len(diseases)]
    confidence = 0.5 + val * 0.5 if disease["name"] != "healthy" else 0.2 + val * 0.3
    
    return {
        "disease": disease["name"],
        "severity": disease["severity"],
        "confidence": round(confidence, 3),
        "affected_area": round(val * 100, 1)
    }


def get_risk_level(confidence: float, severity: str) -> str:
    """Determine risk level based on disease confidence and severity."""
    if severity == "high" and confidence > 0.7:
        return "High"
    elif severity in ["medium", "high"] and confidence > 0.5:
        return "Medium"
    else:
        return "Low"


def get_recommendations(disease: str, risk: str) -> list:
    """Get actionable recommendations based on disease and risk."""
    recommendations_map = {
        "blight": {
            "High": [
                "Apply copper-based fungicide immediately",
                "Remove infected plant material within 24 hours",
                "Increase field ventilation to reduce humidity",
                "Isolate infected plants from healthy ones",
                "Inspect entire field for spread"
            ],
            "Medium": [
                "Monitor daily for disease progression",
                "Apply preventive fungicide",
                "Reduce irrigation to lower humidity",
                "Prune infected leaves carefully",
                "Schedule follow-up inspection in 3 days"
            ],
            "Low": [
                "Maintain routine monitoring",
                "Ensure good field drainage",
                "Keep records of observations",
                "Avoid overhead irrigation"
            ]
        },
        "rust": {
            "High": [
                "Apply sulfur-based fungicide immediately",
                "Increase air circulation around plants",
                "Remove and destroy infected leaves",
                "Avoid working in wet field conditions",
                "Quarantine affected area"
            ],
            "Medium": [
                "Monitor closely every 2-3 days",
                "Apply preventive sulfur dust",
                "Space plants for better air flow",
                "Remove early-infected leaves",
                "Prepare fungicide for rapid deployment"
            ],
            "Low": [
                "Continue regular scouting",
                "Maintain plant spacing standards",
                "Ensure adequate irrigation"
            ]
        },
        "mildew": {
            "High": [
                "Apply potassium bicarbonate fungicide",
                "Reduce leaf wetness duration",
                "Increase field temperature and ventilation",
                "Reduce nitrogen fertilizer temporarily",
                "Apply treatment every 7-10 days"
            ],
            "Medium": [
                "Monitor humidity levels closely",
                "Apply preventive sulfur treatment",
                "Prune dense canopy for air circulation",
                "Reduce irrigation frequency",
                "Schedule follow-up spray"
            ],
            "Low": [
                "Standard monitoring protocol",
                "Maintain good canopy management",
                "Optimize irrigation timing"
            ]
        },
        "spot": {
            "High": [
                "Apply copper or chlorothalonil fungicide",
                "Remove all infected leaves immediately",
                "Improve drainage to reduce surface moisture",
                "Sterilize tools before moving between plants",
                "Monitor neighboring plants daily"
            ],
            "Medium": [
                "Apply preventive fungicide spray",
                "Remove heavily spotted leaves",
                "Ensure good drainage",
                "Monitor neighboring plants",
                "Plan follow-up inspection"
            ],
            "Low": [
                "Continue normal plant care",
                "Watch for symptom progression",
                "Maintain good sanitation practices"
            ]
        },
        "healthy": {
            "High": [
                "Continue current management practices",
                "Maintain regular monitoring schedule",
                "Keep detailed field records"
            ],
            "Medium": [
                "Monitor for early symptom development",
                "Maintain preventive spray schedule",
                "Keep field clean and weed-free"
            ],
            "Low": [
                "Routine maintenance only",
                "Standard monitoring practices"
            ]
        }
    }
    return recommendations_map.get(disease, {}).get(risk, ["No specific recommendations"])


def analyze_leaf_image(filename: str, temperature: float = 27.5, humidity: float = 78.0,
                      soil_moisture: float = 55.0, rainfall: float = 3.2) -> dict:
    """Analyze leaf image and generate report."""
    
    # Predict disease
    prediction = predict_disease_from_image(filename)
    risk = get_risk_level(prediction["confidence"], prediction["severity"])
    recommendations = get_recommendations(prediction["disease"], risk)
    
    # Environment favorability
    t_score = max(0.0, 1 - abs(temperature - 25) / 15)
    h_score = max(0.0, min(1.0, humidity / 100.0))
    s_score = max(0.0, min(1.0, soil_moisture / 100.0))
    r_score = 1.0 if rainfall > 2 else rainfall / 2.0
    env_score = (0.35 * t_score) + (0.35 * h_score) + (0.2 * s_score) + (0.1 * r_score)
    env_score = round(max(0.0, min(1.0, env_score)), 3)
    
    # Composite risk
    composite = 0.6 * prediction["confidence"] + 0.4 * env_score
    composite = round(max(0.0, min(1.0, composite)), 3)
    
    return {
        "image_name": filename,
        "analysis": {
            "disease": prediction["disease"],
            "severity": prediction["severity"],
            "confidence": prediction["confidence"],
            "affected_area_percent": prediction["affected_area"],
            "risk_level": risk,
            "risk_score": composite
        },
        "environment": {
            "temperature": temperature,
            "humidity": humidity,
            "soil_moisture": soil_moisture,
            "rainfall": rainfall,
            "favorability_score": env_score
        },
        "recommendations": recommendations
    }


def print_analysis_report(result: dict):
    """Print formatted analysis report."""
    analysis = result["analysis"]
    env = result["environment"]
    
    risk_icon = "🔴" if analysis["risk_level"] == "High" else "🟡" if analysis["risk_level"] == "Medium" else "🟢"
    
    print("\n" + "="*90)
    print(f"LEAF IMAGE ANALYSIS REPORT - {result['image_name'].upper()}")
    print("="*90)
    
    print(f"\n📊 DISEASE ANALYSIS")
    print("-"*90)
    print(f"  Disease Detected:        {analysis['disease'].upper()}")
    print(f"  Severity:                {analysis['severity'].upper()}")
    print(f"  Confidence Score:        {(analysis['confidence']*100):.1f}%")
    print(f"  Affected Leaf Area:      {analysis['affected_area_percent']:.1f}%")
    print(f"  Risk Level:              {risk_icon} {analysis['risk_level'].upper()}")
    print(f"  Composite Risk Score:    {(analysis['risk_score']*100):.1f}/100")
    
    print(f"\n🌡️  ENVIRONMENTAL CONDITIONS")
    print("-"*90)
    print(f"  Temperature:             {env['temperature']:.1f}°C")
    print(f"  Humidity:                {env['humidity']:.1f}%")
    print(f"  Soil Moisture:           {env['soil_moisture']:.1f}%")
    print(f"  Rainfall:                {env['rainfall']:.1f}mm")
    print(f"  Disease Favorability:    {(env['favorability_score']*100):.1f}% (conducive to disease spread)")
    
    print(f"\n💡 ACTIONABLE RECOMMENDATIONS")
    print("-"*90)
    for i, rec in enumerate(result["recommendations"], 1):
        print(f"  {i}. {rec}")
    
    print("\n" + "="*90 + "\n")


def main():
    print("\n\n")
    print("╔" + "="*88 + "╗")
    print("║" + " "*88 + "║")
    print("║" + "🌾 LEAF IMAGE ANALYSIS - DEMO OUTPUTS".center(88) + "║")
    print("║" + " "*88 + "║")
    print("╚" + "="*88 + "╝")
    
    # Sample images with different conditions
    test_cases = [
        {
            "filename": "leaf_tomato_blight.jpg",
            "temp": 28.5,
            "humidity": 85.0,
            "soil": 65.0,
            "rainfall": 5.2
        },
        {
            "filename": "leaf_wheat_rust.jpg",
            "temp": 22.0,
            "humidity": 70.0,
            "soil": 45.0,
            "rainfall": 2.5
        },
        {
            "filename": "leaf_grape_mildew.jpg",
            "temp": 25.0,
            "humidity": 90.0,
            "soil": 55.0,
            "rainfall": 1.5
        },
        {
            "filename": "leaf_corn_spot.jpg",
            "temp": 26.0,
            "humidity": 65.0,
            "soil": 50.0,
            "rainfall": 0.5
        },
        {
            "filename": "leaf_healthy.jpg",
            "temp": 23.0,
            "humidity": 60.0,
            "soil": 50.0,
            "rainfall": 1.0
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n{'═'*90}")
        print(f"TEST CASE {i} - {case['filename']}")
        print(f"{'═'*90}")
        
        result = analyze_leaf_image(
            filename=case["filename"],
            temperature=case["temp"],
            humidity=case["humidity"],
            soil_moisture=case["soil"],
            rainfall=case["rainfall"]
        )
        
        print_analysis_report(result)
    
    print("\n" + "="*90)
    print("✅ ANALYSIS COMPLETE - All test cases processed")
    print("="*90)
    print("\n📝 Summary:")
    print("  • Each leaf image is analyzed for disease presence")
    print("  • Environmental conditions are evaluated for disease favorability")
    print("  • Risk levels are computed based on disease severity and environment")
    print("  • Specific actionable recommendations are generated for farmers")
    print("\n✨ Upload images via http://localhost:8080 for real-time analysis\n")


if __name__ == "__main__":
    main()
