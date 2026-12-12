
import streamlit as st
from PIL import Image
from datetime import datetime

# ==========================================
# AGROGUARD AI - SMART AGRICULTURE SYSTEM
# ==========================================

st.set_page_config(
    page_title="AgroGuard AI",
    page_icon="🌱",
    layout="wide"
)

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>
.main {
    background-color: #f5faf5;
}
h1 {
    color: #176b36;
}
h2, h3 {
    color: #237a42;
}
.stButton>button {
    background-color: #16833d;
    color: white;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.title("🌱 AGROGUARD AI")
st.subheader("Smart Crop and Animal Health Detection System")

st.write(
    "An agricultural assistant for identifying possible "
    "crop pests, plant diseases and animal health problems."
)

st.info(
    "This is a symptom-based prototype. It does not yet use "
    "an AI model to diagnose uploaded images."
)

# ---------- SIDEBAR ----------
st.sidebar.title("🌿 AgroGuard AI")
st.sidebar.write("Agricultural Technology Platform")
page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Crop Pest Detection",
        "Crop Disease Detection",
        "Animal Disease Screening",
        "Livestock Health Screening",
        "About"
    ]
)

# ---------- DATABASE ----------
crop_pest_advice = {
    "Holes in leaves": (
        "Possible leaf-feeding insects",
        "Inspect leaves for caterpillars, beetles and feeding damage. "
        "Check the underside of leaves."
    ),
    "Curled leaves": (
        "Possible aphids, whiteflies or other sucking insects",
        "Inspect young shoots and leaf undersides for insects."
    ),
    "Damaged stems": (
        "Possible stem borers",
        "Check stems for holes, frass and internal damage."
    ),
    "Insects visible": (
        "Possible insect infestation",
        "Photograph the insects clearly and seek identification "
        "from an agricultural extension officer."
    ),
    "Damaged fruits": (
        "Possible fruit-feeding pests",
        "Inspect damaged fruits for entry holes and larvae."
    )
}

crop_disease_advice = {
    "Yellow leaves": (
        "Possible nutrient deficiency, water stress or disease",
        "Check soil moisture, roots and the pattern of yellowing."
    ),
    "Brown spots": (
        "Possible leaf spot disease",
        "Check whether spots are spreading. Avoid handling "
        "healthy plants after touching affected plants."
    ),
    "White powder on leaves": (
        "Possible powdery mildew",
        "Inspect affected leaves and seek local crop disease advice."
    ),
    "Wilting": (
        "Possible root disease, water stress or vascular disease",
        "Check soil moisture, roots and stems."
    ),
    "Rotting": (
        "Possible fungal or bacterial infection",
        "Remove neither plants nor apply chemicals without "
        "confirming the cause and following local guidance."
    ),
    "Stunted growth": (
        "Possible disease, pests or nutrient deficiency",
        "Check roots, soil and surrounding plants."
    )
}

animal_advice = {
    "Coughing": (
        "Possible respiratory illness",
        "Separate the affected animal when appropriate, "
        "improve ventilation and contact a veterinarian."
    ),
    "Diarrhea": (
        "Possible digestive infection or parasite problem",
        "Provide access to clean water and seek veterinary assessment."
    ),
    "Loss of appetite": (
        "Possible illness or digestive problem",
        "Monitor drinking, eating and behavior. Contact a veterinarian."
    ),
    "Skin wounds or lesions": (
        "Possible skin infection, parasites or injury",
        "Avoid sharing equipment between affected and healthy animals. "
        "Arrange veterinary examination."
    ),
    "Difficulty breathing": (
        "Potentially serious respiratory problem",
        "Seek urgent veterinary attention."
    ),
    "Weakness": (
        "Possible infection, nutritional problem or other illness",
        "Keep the animal comfortable and arrange veterinary assessment."
    ),
    "Lameness": (
        "Possible foot, joint or injury problem",
        "Limit unnecessary movement and contact a veterinarian."
    ),
    "Swelling": (
        "Possible injury, inflammation or infection",
        "Arrange veterinary examination, especially if swelling is severe."
    ),
    "Sudden death": (
        "Possible serious infectious or toxic condition",
        "Contact veterinary and animal health authorities immediately. "
        "Do not open the carcass or move it unnecessarily."
    )
}

# ---------- SHARED FUNCTIONS ----------
def show_image():
    uploaded = st.file_uploader(
        "Upload a photograph",
        type=["jpg", "jpeg", "png"],
        key="photo"
    )

    if uploaded:
        image = Image.open(uploaded).convert("RGB")
        st.image(
            image,
            caption="Uploaded photograph",
            use_container_width=True
        )
        return uploaded.name

    return None


def show_result(title, advice, details):
    st.success("Inspection suggestions generated")

    st.markdown("### 🔍 Possible identification")
    st.subheader(title)

    st.markdown("### 💡 Recommended next steps")
    st.write(advice)

    st.warning(
        "This is not a confirmed diagnosis. "
        "Consult a qualified agricultural or veterinary professional."
    )

    report = f"""
AGROGUARD AI - INSPECTION REPORT

Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}

Possible identification:
{title}

Observed symptoms:
{details}

Recommendations:
{advice}

NOTE:
This is a preliminary screening suggestion, not a confirmed diagnosis.
"""

    st.download_button(
        "📥 Download inspection report",
        data=report,
        file_name="agroguard_report.txt",
        mime="text/plain"
    )


def crop_page(title, advice_database, options):
    st.header(title)

    crop = st.selectbox(
        "Select crop",
        [
            "Maize",
            "Tomatoes",
            "Beans",
            "Cabbage",
            "Potatoes",
            "Kale (Sukuma wiki)"
        ]
    )

    st.write("Upload a clear photograph of the affected crop.")

    photo = show_image()

    symptoms = st.multiselect(
        "Select visible symptoms",
        options
    )

    if st.button("🔍 ANALYZE CROP"):
        if photo is None:
            st.error("Please upload a photograph.")
        elif not symptoms:
            st.error("Please select at least one symptom.")
        else:
            st.markdown("## Inspection results")

            for symptom in symptoms:
                title, advice = advice_database[symptom]

                st.markdown(f"### 🌿 {title}")
                st.write("Crop:", crop)
                st.write("Observed symptom:", symptom)
                st.info(advice)

            st.warning(
                "The application suggests possible causes from "
                "symptoms selected by the user. It does not "
                "automatically diagnose the photograph."
            )


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.header("Welcome to AgroGuard AI")

    st.write(
        "AgroGuard AI helps farmers carry out preliminary "
        "screening of crop and livestock health problems."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🌽 Crop protection")
        st.write("• Crop pest screening")
        st.write("• Crop disease screening")
        st.write("• Crop health advice")

    with col2:
        st.markdown("### 🐄 Animal protection")
        st.write("• Animal disease screening")
        st.write("• Livestock health screening")
        st.write("• Veterinary guidance")

    st.divider()

    st.markdown("### How to use the system")

    st.write("1. Choose a detection service from the sidebar.")
    st.write("2. Select the crop or animal.")
    st.write("3. Upload a clear photograph.")
    st.write("4. Select the symptoms you observe.")
    st.write("5. Click Analyze.")
    st.write("6. Review the suggestions and download your report.")

# ==========================================
# CROP PEST DETECTION
# ==========================================

elif page == "Crop Pest Detection":

    crop_page(
        "🌽 Crop Pest Detection",
        crop_pest_advice,
        list(crop_pest_advice.keys())
    )

# ==========================================
# CROP DISEASE DETECTION
# ==========================================

elif page == "Crop Disease Detection":

    crop_page(
        "🍃 Crop Disease Detection",
        crop_disease_advice,
        list(crop_disease_advice.keys())
    )

# ==========================================
# ANIMAL DISEASE SCREENING
# ==========================================

elif page == "Animal Disease Screening":

    st.header("🐄 Animal Disease Screening")

    animal = st.selectbox(
        "Select animal",
        [
            "Cattle",
            "Goats",
            "Sheep",
            "Poultry",
            "Pigs",
            "Rabbits"
        ]
    )

    photo = show_image()

    symptoms = st.multiselect(
        "Select observed animal symptoms",
        list(animal_advice.keys())
    )

    if st.button("🔍 ANALYZE ANIMAL"):
        if photo is None:
            st.error("Please upload an animal photograph.")
        elif not symptoms:
            st.error("Please select observed symptoms.")
        else:
            st.markdown("## Screening results")

            for symptom in symptoms:
                title, advice = animal_advice[symptom]

                st.markdown(f"### 🩺 {title}")
                st.write("Animal:", animal)
                st.write("Observed symptom:", symptom)
                st.info(advice)

                if symptom in [
                    "Difficulty breathing",
                    "Sudden death"
                ]:
                    st.error(
                        "Urgent veterinary attention is required."
                    )

            st.warning(
                "These are preliminary screening suggestions, "
                "not veterinary diagnoses."
            )

# ==========================================
# LIVESTOCK HEALTH SCREENING
# ==========================================

elif page == "Livestock Health Screening":

    st.header("🐑 Livestock Health Screening")

    st.write(
        "Use this section to record livestock health observations "
        "and identify possible problems that require attention."
    )

    animal = st.selectbox(
        "Livestock type",
        [
            "Cattle",
            "Goats",
            "Sheep",
            "Poultry",
            "Pigs",
            "Rabbits"
        ]
    )

    age = st.text_input("Animal age (optional)")

    photo = show_image()

    symptoms = st.multiselect(
        "Health observations",
        list(animal_advice.keys())
    )

    if st.button("CHECK LIVESTOCK HEALTH"):

        if not symptoms:
            st.error("Select at least one observation.")

        else:
            st.markdown("## Livestock health report")

            st.write("Animal type:", animal)

            if age:
                st.write("Age:", age)

            for symptom in symptoms:
                title, advice = animal_advice[symptom]

                st.markdown(f"### {title}")
                st.info(advice)

            if not photo:
                st.caption(
                    "No photograph was uploaded. "
                    "You can still record health observations."
                )

            if any(
                symptom in ["Difficulty breathing", "Sudden death"]
                for symptom in symptoms
            ):
                st.error(
                    "Urgent veterinary or animal health authority "
                    "attention is required."
                )

            st.warning(
                "A veterinarian must confirm the cause before treatment."
            )

# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "About":

    st.header("About AgroGuard AI")

    st.write(
        "AgroGuard AI is an agricultural technology project "
        "designed to help farmers screen for possible crop "
        "and livestock health problems."
    )

    st.markdown("### Main objectives")

    st.write("• Support crop protection.")
    st.write("• Improve awareness of crop diseases.")
    st.write("• Support livestock health monitoring.")
    st.write("• Provide preliminary agricultural guidance.")
    st.write("• Encourage early consultation with experts.")

    st.markdown("### Technology")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Pillow")
    st.write("• Artificial intelligence integration planned.")

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "© 2026 AgroGuard AI | Smart Agriculture Technology"
)

st.caption(
    "For educational and preliminary screening purposes. "
    "Not a replacement for professional diagnosis."
)

