import gradio as gr
import csv
from datetime import datetime

from src.retriever import Retriever
from src.response_generator import generate_response
from src.translator import translate_to_english
from src.intent_classifier import detect_intent
from src.eligibility_engine import recommend_scheme
from src.comparison_engine import compare_schemes
from src.profile_extractor import extract_profile


retriever = Retriever()


def log_query(query, translated_query, intent):

    with open(
        "outputs/logs/queries.csv",
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now(),
            query,
            translated_query,
            intent
        ])


def healthcare_assistant(query):

    try:

        # Translate query to English
        translated_query = translate_to_english(query)

        print(f"Original Query: {query}")
        print(f"Translated Query: {translated_query}")
        
        profile = extract_profile(
            translated_query
        )
        print("Profile:", profile)

        # Detect intent
        intent = detect_intent(translated_query)

        # Log query
        log_query(
            query,
            translated_query,
            intent
        )

        print(f"Intent: {intent}")

        # ==========================
        # Comparison Mode
        # ==========================

        if intent == "comparison":

            return compare_schemes(
                translated_query
            )
            
                      
            

        # ==========================
        # Recommendation Mode
        # ==========================

        if intent == "recommendation":

            recommendations = recommend_scheme(
                translated_query,
                retriever,
                profile
             
            )

            print(
                f"Recommendations: {recommendations}"
            )

            if recommendations:

                output = f"""
       # 👤 User Profile

**Age:** {profile.get('age', 'Unknown')}
**Gender:** {profile.get('gender', 'Unknown')}
**Income:** {profile.get('income', 'Unknown')}
**Employment:** {profile.get('employment', 'Unknown')}         
# 🎯 Top Recommended Schemes

"""

                for i, rec in enumerate(
                    recommendations,
                    start=1
                ):

                    output += f"""
## {i}. {rec['scheme']}

**Reason:** {rec['reason']}

**Confidence:** {rec['confidence']}

"""

                output += f"""
## 🌐 Interpreted Query

{translated_query}
"""

                return output

        # ==========================
        # Information Retrieval Mode
        # ==========================

        results = retriever.retrieve(
            translated_query,
            k=1
        )

        best_result = results[0]

        best_chunk = best_result["text"]

        source = best_result["source"]

        response = generate_response(
            best_chunk
        )

        return f"""
# 🏥 {response['Scheme Name']}

## 📋 Eligibility
{response['Eligibility']}

## 💰 Benefits
{response['Benefits']}

## 📄 Required Documents
{response['Required Documents']}

## 🩺 Coverage
{response['Coverage']}

## 📚 Source
{source}
"""

    except Exception as e:

        return f"Error: {str(e)}"


demo = gr.Interface(
    fn=healthcare_assistant,

    inputs=gr.Textbox(
        lines=3,
        label="Ask a Healthcare Question",
        placeholder="""
Who is eligible for Ayushman Bharat?
Tell me about CGHS
I am 75 years old
I am pregnant
My child needs vaccination
Compare PM-JAY and CGHS
मैं 72 साल का हूँ
"""
    ),

    outputs=gr.Markdown(
        label="Response"
    ),

    title="🏥 Multilingual Healthcare Scheme Assistant",

    description="""
Features:
✅ Healthcare Scheme Search
✅ Eligibility Recommendation
✅ Multiple Scheme Recommendations
✅ Scheme Comparison
✅ English Support
✅ Hindi Support
✅ Bengali Support
✅ Query Logging
✅ FAISS-based RAG Retrieval
"""
)

if __name__ == "__main__":
    demo.launch()