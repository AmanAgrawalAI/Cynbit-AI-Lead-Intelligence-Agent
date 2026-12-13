import streamlit as st
import pandas as pd
import joblib
import re
from pathlib import Path

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Cynbit Lead Intelligence AI",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# 2. LOAD TRAINED MODEL
# ==========================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "data" / "cynbit_lead_model.pkl"


@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    model = load_model()
    model_loaded = True
except Exception as e:
    model_loaded = False
    model_error = str(e)


# ==========================================
# 3. INFORMATION EXTRACTION
# ==========================================

def extract_information(inquiry):

    text = inquiry.lower()

    # Budget extraction
    budget_match = re.search(
        r"(?:inr|rs\.?|₹)\s*([\d,]+)",
        inquiry,
        re.IGNORECASE
    )

    budget = None

    if budget_match:
        budget = int(
            budget_match.group(1).replace(",", "")
        )

    
    # Urgency extraction
    if any(word in text for word in [
        "not urgent", "no urgency", "not an urgent",
        "no rush", "not immediately"
    ]):
        urgency = "Low"

    elif any(word in text for word in [
        "immediately", "urgent", "asap",
        "right away", "right now"
    ]):
        urgency = "High"

    elif any(word in text for word in [
        "soon", "within a month", "next month"
    ]):
        urgency = "Medium"

    elif "researching" in text:
        urgency = "Low"

    else:
        urgency = None

    
    # Timeline extraction

    if any(word in text for word in [
        "immediately", "right away", "asap"
    ]):
        timeline = "Immediately"

    elif any(word in text for word in [
        "within 1 week", "within a week",
        "next week", "one week"
    ]):
        timeline = "Within 1 week"

    elif any(word in text for word in [
        "within 1 month", "within a month",
        "next month", "one month"
    ]):
        timeline = "Within 1 month"

    elif any(word in text for word in [
        "within 2 months", "two months", "2 months"
    ]):
        timeline = "Within 2 months"

    elif any(word in text for word in [
        "six months", "6 months"
    ]):
        timeline = "No fixed timeline"

    else:
        timeline = None

    
    # Intent Extraction
    if any(x in text for x in [
        "ready to purchase",
        "ready to buy",
        "ready to proceed"
    ]):
        intent = "Ready to purchase"

    elif any(x in text for x in [
        "requesting a proposal",
        "request a proposal",
        "send a proposal"
    ]):
        intent = "Requesting proposal"

    elif any(x in text for x in [
        "comparing vendors",
        "compare vendors",
        "comparing providers"
    ]):
        intent = "Comparing vendors"

    elif any(x in text for x in [
        "exploring solutions",
        "exploring ai solutions",
        "exploring options"
    ]):
        intent = "Exploring solutions"

    elif any(x in text for x in [
        "research only",
        "only researching",
        "researching only"
    ]):
        intent = "Research only"

    else:
        intent = None

    return {
        "budget": budget,
        "urgency": urgency,
        "timeline": timeline,
        "intent": intent
    }


# ==========================================
# 4. BUSINESS QUALIFICATION RULES
# ==========================================

def business_qualification(budget, urgency, timeline, intent):

    score = 0

    if budget is not None:

        if budget >= 150000:
            score += 3

        elif budget >= 50000:
            score += 2

        elif budget > 0:
            score += 1

    if urgency == "High":
        score += 3

    elif urgency == "Medium":
        score += 2

    if timeline == "Immediately":
        score += 3

    elif timeline == "Within 1 week":
        score += 2

    elif timeline == "Within 1 month":
        score += 1

    if intent in [
        "Ready to purchase",
        "Requesting proposal"
    ]:
        score += 3

    elif intent == "Comparing vendors":
        score += 2

    elif intent == "Exploring solutions":
        score += 1

    if score >= 9:
        category = "Hot"

    elif score >= 5:
        category = "Warm"

    else:
        category = "Cold"

    return category, score


# ==========================================
# 5. HYBRID AI AGENT
# ==========================================

def hybrid_lead_agent(inquiry, information):

    ml_prediction = model.predict([inquiry])[0]

    confidence = 0.0

    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba([inquiry])[0]

        confidence = float(max(probabilities))

    rule_prediction, rule_score = business_qualification(
        information["budget"],
        information["urgency"],
        information["timeline"],
        information["intent"]
    )

    if (
        str(ml_prediction) == rule_prediction
        and confidence >= 0.60
    ):

        final_category = rule_prediction
        status = "Model and Rules Aligned"

    else:

        final_category = "Manual Review"
        status = "Needs Human Review"

    actions = {
        "Hot": "Prioritize this lead and contact the customer quickly.",

        "Warm": "Schedule a follow-up and share relevant service details.",

        "Cold": "Send introductory information and nurture the lead.",

        "Manual Review": "Ask a sales representative to review this inquiry."
    }

    return {
        "ml_prediction": str(ml_prediction),
        "confidence": confidence,
        "rule_prediction": rule_prediction,
        "rule_score": rule_score,
        "final_category": final_category,
        "status": status,
        "recommended_action": actions[final_category]
    }


# ==========================================
# 6. RESPONSE DRAFT GENERATOR
# ==========================================

def generate_response(category, information):

    budget = information["budget"]
    timeline = information["timeline"]

    if category == "Hot":

        subject = "Next Steps Regarding Your AI Project"

        body = f"""
Hello,

Thank you for your interest in our AI solutions.

We understand that you are looking for a solution
and would be happy to discuss your requirements.

Your indicated budget is INR {budget}.
Your expected timeline is {timeline}.

We would like to schedule a short discussion
to understand your business requirements.

Best Regards,
Cynbit Team
"""

    elif category == "Warm":

        subject = "Thank You for Your Interest"

        body = """
Hello,

Thank you for contacting us.

We would be happy to share more information
about our AI solutions and services.

Please let us know a suitable time
for a follow-up discussion.

Best Regards,
Cynbit Team
"""

    elif category == "Cold":

        subject = "Explore Our AI Solutions"

        body = """
Hello,

Thank you for your interest in our services.

We would be glad to introduce our AI solutions
and share useful information with you.

Feel free to contact us when you are ready
to explore your requirements further.

Best Regards,
Cynbit Team
"""

    else:

        subject = "Additional Information Required"

        body = """
Hello,

Thank you for contacting us.

We would like to understand your requirements better.

Could you please share your expected budget,
project timeline and business objectives?

Our team will review your inquiry
and get back to you.

Best Regards,
Cynbit Team
"""

    return subject, body


# ==========================================
# 7. APPLICATION INTERFACE
# ==========================================

st.title("🤖 Cynbit AI Lead Intelligence Agent")

st.markdown(
    "### Intelligent Customer Inquiry Analysis"
)

st.write(
    "Analyze customer inquiries, extract business requirements, "
    "classify leads and generate response drafts."
)

st.divider()

if not model_loaded:

    st.error("Model loading failed.")

    st.code(model_error)

    st.info(
        "Please check whether the trained model exists at "
        "data/cynbit_lead_model.pkl"
    )

    st.stop()


st.success("AI Model Loaded Successfully")

st.subheader("📩 Customer Inquiry")

inquiry = st.text_area(
    "Paste customer inquiry below:",
    height=160,
    placeholder=(
        "Example: We need an AI chatbot for our online store. "
        "Our approved budget is INR 250000. "
        "We are ready to purchase and want to start immediately."
    )
)

if st.button("🚀 Analyze Lead", use_container_width=True):

    if not inquiry.strip():

        st.warning("Please enter a customer inquiry.")

    else:

        information = extract_information(inquiry)

        st.divider()

        st.subheader("1. Extracted Customer Information")

        extracted_df = pd.DataFrame(
            [
                {
                    "Field": key.replace("_", " ").title(),
                    "Extracted Value": (
                        value if value is not None else "Not Found"
                    )
                }
                for key, value in information.items()
            ]
        )

        st.dataframe(
            extracted_df,
            use_container_width=True,
            hide_index=True
        )

        missing_fields = [
            key for key, value in information.items()
            if value is None
        ]

        if missing_fields:

            st.warning(
                "Some information is missing. "
                "Human review or additional customer information is required."
            )

            st.write(
                "Missing fields:",
                ", ".join(missing_fields)
            )

            final_category = "Manual Review"

            result = {
                "ml_prediction": "Not Available",
                "confidence": 0.0,
                "rule_prediction": "Not Available",
                "rule_score": 0,
                "final_category": final_category,
                "status": "Needs More Information",
                "recommended_action": (
                    "Request missing customer information "
                    "before qualification."
                )
            }

        else:

            result = hybrid_lead_agent(
                inquiry,
                information
            )

            final_category = result["final_category"]

        # ==========================================
        # 8. PREDICTION RESULTS
        # ==========================================

        st.divider()

        st.subheader("2. AI Lead Classification")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "ML Prediction",
            result["ml_prediction"]
        )

        col2.metric(
            "Model Confidence",
            f'{result["confidence"] * 100:.2f}%'
        )

        col3.metric(
            "Business Rule Score",
            result["rule_score"]
        )

        st.subheader("3. Final Lead Assessment")

        if final_category == "Hot":

            st.success("🔥 HOT LEAD")

        elif final_category == "Warm":

            st.warning("🟡 WARM LEAD")

        elif final_category == "Cold":

            st.info("🔵 COLD LEAD")

        else:

            st.error("⚠️ MANUAL REVIEW REQUIRED")

        st.write("**Final Category:**", final_category)

        st.write("**Assessment Status:**", result["status"])

        st.write(
            "**Recommended Action:**",
            result["recommended_action"]
        )

        # ==========================================
        # 9. EXPLANATION
        # ==========================================

        st.divider()

        st.subheader("4. Decision Explanation")

        st.write(
            f"ML Prediction: {result['ml_prediction']}"
        )

        st.write(
            f"Rule Prediction: {result['rule_prediction']}"
        )

        st.write(
            f"Business Rule Score: {result['rule_score']}"
        )

        st.caption(
            "The classification uses a prototype ML model "
            "and proposed business qualification rules. "
            "It is not a verified customer or sales decision."
        )

        # ==========================================
        # 10. EMAIL RESPONSE DRAFT
        # ==========================================

        st.divider()

        st.subheader("5. Suggested Customer Response")

        subject, body = generate_response(
            final_category,
            information
        )

        st.text_input(
            "Email Subject",
            value=subject
        )

        st.text_area(
            "Email Draft",
            value=body,
            height=220
        )

        st.download_button(
            "📥 Download Email Draft",
            data=f"Subject: {subject}\n\n{body}",
            file_name="customer_response.txt",
            mime="text/plain"
        )

        st.success("Lead analysis completed successfully.")

st.divider()

st.caption(
    "Cynbit AI Lead Intelligence Agent | "
    "Prototype Version 1.0 | Human review recommended"
)
