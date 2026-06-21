import streamlit as st
import json
import os
from PIL import Image

# Website ka Page Setup (Title aur Design)
st.set_page_config(page_title="MC Ultimate Calculator", page_icon="🎮", layout="centered")

# Custom Dark Theme Styling
st.markdown("""
    <style>
    .main { background-color: #2c3e50; color: #ecf0f1; }
    h1 { color: #2ecc71; text-align: center; }
    .stButton>button { background-color: #e67e22; color: white; border-radius: 5px; width: 100%; }
    </style>
    """, unsafe_allow_html=True)

st.title("🎮 MC Ultimate Web Calculator")
st.write("Apne Minecraft build ka naam likhein ya photo upload karke materials pata karein!")

# Database load karne ka function
def load_database():
    if os.path.exists('database.json'):
        try:
            with open('database.json', 'r') as file:
                return json.load(file)
        except:
            return {}
    return {}

RECIPES = load_database()

# --- TARIQA 1: NAAM SE SEARCH KARNA ---
st.header("🔍 Tariqa 1: Naam se search karein")
build_name_input = st.text_input("Build ka naam likhein (e.g., gojo, iron farm, goku):").strip().lower()

if st.button("Search Materials"):
    if build_name_input:
        if build_name_input in RECIPES:
            st.success(f"Result for: {build_name_input.upper()}")
            
            # Preview Photo Check Karna
            photo_found = False
            for ext in ['.jpg', '.png', '.jpeg', '.bmp']:
                potential_path = f"{build_name_input}{ext}"
                if os.path.exists(potential_path):
                    img = Image.open(potential_path)
                    st.image(img, caption=f"{build_name_input.upper()} Preview", width=300)
                    photo_found = True
                    break
            
            # Materials Dikhana
            st.subheader("📐 Required Materials:")
            for item, amount in RECIPES[build_name_input].items():
                st.write(f"➡️ **{item.upper()}**: {amount}")
        else:
            st.error(f"Error: '{build_name_input}' database mein nahi mila!")
    else:
        st.warning("Bhai, pehle naam toh likho!")

st.markdown("---")

# --- TARIQA 2: PHOTO UPLOAD KARNA ---
st.header("📸 Tariqa 2: Photo upload karein")
uploaded_file = st.file_uploader("Apne build ki photo yahan drop ya upload karein", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # Uploaded image dikhana
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Build Photo", width=300)
    
    # File name se build ka naam nikalna
    file_title, _ = os.path.splitext(uploaded_file.name)
    build_name_photo = file_title.replace('_', ' ').strip().lower()
    
    st.success(f"Detected Build: {build_name_photo.upper()}")
    
    if build_name_photo in RECIPES:
        st.subheader("📐 Required Materials:")
        for item, amount in RECIPES[build_name_photo].items():
            st.write(f"➡️ **{item.upper()}**: {amount}")
    else:
        st.error(f"Error: '{build_name_photo}' database mein nahi mila! Photo ka naam database se match hona chahiye.")