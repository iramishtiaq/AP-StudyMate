from dotenv import load_dotenv
import os
load_dotenv()

OPENAI_API_KEY = (
    os.getenv("OPENAI_API_KEY")
    or st.secrets.get("OPENAI_API_KEY")
)

# -------------------------------------------------
# Course Configuration
# -------------------------------------------------

COURSES = {
    "ap_csa": {
        "name": "AP Computer Science A",
        "icon": "💻",
        "description": "Java programming and object-oriented programming.",
    },

    "ap_csp": {
        "name": "AP Computer Science Principles",
        "icon": "🌐",
        "description": "Computing systems, data, algorithms and the Internet.",
    },
}