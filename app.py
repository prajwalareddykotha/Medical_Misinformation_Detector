from flask import Flask, render_template, request, jsonify
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np
import re
import os

app = Flask(__name__)

class MedicalDetector:
    def __init__(self):
        self.model = None
        self.sentence_model = None
        self.load_models()
    
    def load_models(self):
        """Load the trained models"""
        try:
            # Load Random Forest model
            with open('models/st_rf_model.pkl', 'rb') as f:
                self.model = pickle.load(f)
            
            # Load Sentence Transformer
            self.sentence_model = SentenceTransformer('models/sentence_model')
            
            print("✅ Models loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading models: {e}")
    
    def predict(self, text):
        """Predict if text is misinformation"""
        if self.model is None or self.sentence_model is None:
            return {"error": "Models not loaded"}
        
        try:
            # Generate embedding
            embedding = self.sentence_model.encode([text])
            
            # Make prediction
            prediction = self.model.predict(embedding)[0]
            probability = self.model.predict_proba(embedding)[0][1]
            
            # Get sources and analysis
            sources = self.get_sources(text, prediction)
            analysis = self.analyze_claim(text)
            recommendation = self.get_recommendation(prediction, probability)
            
            return {
                'prediction': 'Misinformation' if prediction == 1 else 'Factual',
                'confidence': float(probability),
                'sources': sources,
                'analysis': analysis,
                'recommendation': recommendation
            }
            
        except Exception as e:
            return {"error": f"Prediction error: {str(e)}"}
    
    def get_sources(self, text, prediction):
        """Get relevant verification sources based on content"""
        topic = self.detect_topic(text)
        
        base_sources = {
            "vaccine_safety": {
                "primary": "https://www.who.int/news-room/questions-and-answers/item/vaccines-and-immunization-safety",
                "supporting": [
                    "https://www.cdc.gov/vaccinesafety/concerns/autism.html",
                    "https://www.nichd.nih.gov/health/topics/vaccinecondition/Pages/default.aspx",
                    "https://www.factcheck.org/2020/02/the-facts-on-vaccine-safety/"
                ]
            },
            "cancer_treatments": {
                "primary": "https://www.cancer.gov/about-cancer/treatment/cam",
                "supporting": [
                    "https://www.mayoclinic.org/tests-procedures/cancer-treatment/about/pac-20393344",
                    "https://www.cancer.net/navigating-cancer-care/how-cancer-treated",
                    "https://www.factcheck.org/2018/07/misinformation-on-alternative-cancer-treatments/"
                ]
            },
            "covid_19": {
                "primary": "https://www.who.int/emergencies/diseases/novel-coronavirus-2019/question-and-answers-hub",
                "supporting": [
                    "https://www.cdc.gov/coronavirus/2019-ncov/vaccines/facts.html",
                    "https://coronavirus.jhu.edu/",
                    "https://www.reuters.com/fact-check/about"
                ]
            },
            "nutrition": {
                "primary": "https://www.hsph.harvard.edu/nutritionsource/",
                "supporting": [
                    "https://www.myplate.gov/",
                    "https://www.mayoclinic.org/healthy-lifestyle/nutrition-and-healthy-eating",
                    "https://www.factcheck.org/category/health/"
                ]
            },
            "general_health": {
                "primary": "https://pubmed.ncbi.nlm.nih.gov/",
                "supporting": [
                    "https://www.who.int/health-topics",
                    "https://www.cochranelibrary.com/",
                    "https://www.nih.gov/health-information"
                ]
            }
        }
        
        topic_sources = base_sources.get(topic, base_sources["general_health"])
        
        if prediction == 1:
            return {
                "primary": topic_sources["primary"],
                "supporting": topic_sources["supporting"]
            }
        else:
            return {
                "primary": "https://pubmed.ncbi.nlm.nih.gov/",
                "supporting": [
                    "https://www.cochranelibrary.com/",
                    "https://www.who.int/health-topics",
                    topic_sources["primary"]
                ]
            }
    
    def detect_topic(self, text):
        text_lower = text.lower()
        if any(word in text_lower for word in ['vaccine', 'immunization', 'vaccinate', 'shot']):
            return "vaccine_safety"
        elif any(word in text_lower for word in ['cancer', 'tumor', 'chemotherapy', 'radiation']):
            return "cancer_treatments"
        elif any(word in text_lower for word in ['covid', 'coronavirus', 'pandemic', 'mask']):
            return "covid_19"
        elif any(word in text_lower for word in ['diet', 'nutrition', 'food', 'vitamin', 'supplement']):
            return "nutrition"
        else:
            return "general_health"
    
    def analyze_claim(self, text):
        return {
            'word_count': len(text.split()),
            'has_absolute_terms': len(re.findall(r'\b(always|never|completely|absolutely|definitely)\b', text.lower())),
            'has_hedging': len(re.findall(r'\b(may|might|could|possibly|perhaps|some)\b', text.lower())),
            'has_study_refs': len(re.findall(r'\b(study|research|data|evidence|trial)\b', text.lower()))
        }
    
    def get_recommendation(self, prediction, confidence):
        if prediction == 1:
            if confidence > 0.7:
                return "High confidence of misinformation. Verify with provided sources before sharing."
            else:
                return "Possible misinformation. Recommended to verify with credible medical sources."
        else:
            if confidence > 0.7:
                return "Likely factual. Supporting evidence available from medical sources."
            else:
                return "Appears factual. Context and individual factors should be considered."


# Initialize detector
detector = MedicalDetector()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    try:
        # Handle JSON request (e.g. from fetch or axios)
        if request.is_json:
            data = request.get_json()
            claim = data.get('claim', '').strip()
        else:
            # Handle normal HTML form POST
            claim = request.form.get('claim', '').strip()

        if not claim:
            return jsonify({'error': 'No claim provided'}), 400

        if len(claim) < 10:
            return jsonify({'error': 'Claim too short. Please provide at least 10 characters.'}), 400

        # Make prediction
        result = detector.predict(claim)
        return jsonify(result)

    except Exception as e:
        return jsonify({'error': f'Analysis failed: {str(e)}'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
