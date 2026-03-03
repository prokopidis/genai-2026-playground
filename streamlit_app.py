import streamlit as st
import logging
import base64
from pathlib import Path
import requests
from openai import OpenAI, OpenAIError

# Configure logging
logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration Constants
# TCREI Prompt Engineering Framework Guidelines:
# T: TASK - Define exactly what you want the AI to do. Use clear, action-oriented verbs.
# C: CONTEXT & ROLE - Give the AI a persona & explain the situation (why are we doing this?).
# R: REFERENCES & RESOURCES - Provide examples or format samples of what a good response looks like.
# E: EVALUATION CRITERIA - Set constraints (length, style, language) and define success.
# I: ITERATE - Refining your prompt based on the output you receive to improve results.
MODEL_NAME = st.secrets.get("LLM_CREDENTIALS", {}).get("MODEL_NAME", "openai/gpt-oss-120b:free")

CLASS_NAME = "GENAI 2026"

def query_llm(prompt: str, api_key: str, api_endpoint: str, model_name: str) -> str:
    """
    Executes a request to the Krikri API using the OpenAI client library.
    """
    if not api_key:
        return "Error: API Key is missing. Please configure the application."
    
    if not api_endpoint:
        return "Error: API Endpoint is missing."

    # Display debug info in the UI
    with st.expander("🔍 Debug: Request Details"):
        st.write(f"**Model:** `{model_name}`")
        st.write(f"**Endpoint:** `{api_endpoint}`")
        st.markdown("**Prompt Sent:**")
        st.code(prompt, language="text")

    try:
        # Initialize the client with the custom endpoint
        client = OpenAI(
            api_key=api_key,
            base_url=api_endpoint
        )

        logger.info(f"Sending request to {api_endpoint} using model {model_name}")
        
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7, 
            max_tokens=500
        )
        print(response)
        logger.info(f"Response type: {type(response)}")
        logger.info(f"Response content: {response}")

        if isinstance(response, str):
            st.error("API returned a string instead of a structured response.")
            with st.expander("📝 Debug: Raw Response Content"):
                st.code(response, language="text")
            logger.warning("Response is a string, returning it directly.")
            return response

        with st.expander("📝 Debug: Raw Response Content"):
            st.code(str(response), language="text")

        return response.choices[0].message.content

    except OpenAIError as e:
        logger.error(f"OpenAI API Error: {e}")
        return f"API Error: {str(e)}"
    except Exception as e:
        logger.error(f"General Error: {e}")
        return f"An unexpected error occurred: {str(e)}"

def project_concept_explainer(api_key: str, api_endpoint: str, model_name: str):
    """
    Complete Implementation: Concept Explainer.
    """
    st.header("Concept Explainer")
    st.write("Enter a complex topic and select an audience.")

    # Main Input
    topic_input = st.text_area("Enter the concept to explain", height=100)
    
    # Configuration Options (Vertical Layout)
    target_audience = st.selectbox(
        "Target Audience",
        ["Five-year-old", "High School Student", "University Professor"]
    )
    
    output_language = st.radio(
        "Output Language",
        ["English", "Greek"],
        horizontal=True 
    )

    if st.button("Generate Explanation"):
        if not topic_input:
            st.warning("Please enter a topic first.")
            return
        
        # TCREI structured prompt (Skeleton for students)
        final_prompt = (
            f"### TASK\n"
            f"[YOUR INPUT HERE (Task for explaining: {topic_input})]\n\n"
            f"### CONTEXT & ROLE\n"
            f"[YOUR INPUT HERE (Context & Role for: {target_audience})]\n\n"
            f"### REFERENCES\n"
            f"[YOUR INPUT HERE (Examples/References for a good explanation)]\n\n"
            f"### EVALUATION CRITERIA\n"
            f"[YOUR INPUT HERE (Rules for: {target_audience} and {output_language})]"
        )
        
        with st.spinner(f"Consulting {model_name}..."):
            result = query_llm(final_prompt, api_key, api_endpoint, model_name)
            
        st.subheader("Result")
        st.markdown(result)

def project_guess_the_movie(api_key: str, api_endpoint: str, model_name: str):
    """
    Project Skeleton: Guess the Movie. 
    Challenge for Students: 
    1. Prompt the AI to provide both clues AND the answer in a structured way (e.g., 'CLUES: ... | ANSWER: ...').
    2. Parse the result to display clues to the user but hide the answer in st.session_state.
    3. Implement the logic to check the user's guess against the hidden answer.
    """
    st.header("🎬 Guess the Movie")
    st.write("The AI will give you clues, and you have to guess the movie title!")

    # Initialize session state for the game
    if 'movie_clues' not in st.session_state:
        st.session_state.movie_clues = None
    if 'movie_answer' not in st.session_state:
        st.session_state.movie_answer = None

    if st.button("Get New Movie Clues"):
        # TCREI structured prompt (Skeleton for students)
        # HINT: Tell the AI exactly how to format its output so you can split() it in Python.
        final_prompt = (
            f"### TASK\n"
            f"[YOUR INPUT HERE (Task: Pick a random movie and provide clues + answer in a specific format)]\n\n"
            f"### CONTEXT & ROLE\n"
            f"[YOUR INPUT HERE]\n\n"
            f"### REFERENCES\n"
            f"[YOUR INPUT HERE (Format Example: CLUES: The clues here... | ANSWER: The title here)]\n\n"
            f"### EVALUATION CRITERIA\n"
            f"[YOUR INPUT HERE (Must include both parts, no spoilers in clues)]"
        )
        with st.spinner("Generating game..."):
            raw_result = query_llm(final_prompt, api_key, api_endpoint, model_name)
            
            # STUDENT LOGIC HERE:
            # 1. Parse 'raw_result' 
            # 2. Store parts in st.session_state.movie_clues and st.session_state.movie_answer
            st.session_state.movie_clues = raw_result # Placeholder
            st.session_state.movie_answer = "???"    # Placeholder
    
    # Display the clues if they exist
    if st.session_state.movie_clues:
        st.info(f"**Clues:**\n{st.session_state.movie_clues}")
        
        user_guess = st.text_input("What is your guess?")
        
        if st.button("Check Guess"):
            # STUDENT LOGIC HERE:
            # Compare user_guess with st.session_state.movie_answer
            # You can use plain Python or another LLM call to catch 'close' guesses!
            st.write(f"Implementation needed! You guessed '{user_guess}'.")
            st.write(f"The hidden answer was: {st.session_state.movie_answer}")

def project_style_mimic(api_key: str, api_endpoint: str, model_name: str):
    """
    Project Skeleton: Style Mimicry.
    Students: Implement diverse author selection and specific style instructions.
    """
    st.header("✍️ Style Mimicry")
    st.write("Write something in the style of a famous author.")

    author = st.selectbox("Choose an Author", ["Konstantinos Kavafis", "William Shakespeare", "Nikos Kazantzakis", "Ernest Hemingway"])
    topic = st.text_input("What should they write about?")
    
    if st.button("Write!"):
        if not topic:
            st.warning("Please enter a topic.")
            return
        
        # TCREI structured prompt (Skeleton for students)
        final_prompt = (
            f"### TASK\n"
            f"[YOUR INPUT HERE (Task: Write about '{topic}' in the style of '{author}')]\n\n"
            f"### CONTEXT & ROLE\n"
            f"[YOUR INPUT HERE (Persona of '{author}')]\n\n"
            f"### REFERENCES\n"
            f"[YOUR INPUT HERE (Stylistic markers for '{author}')]\n\n"
            f"### EVALUATION CRITERIA\n"
            f"[YOUR INPUT HERE (Success rules for this style)]"
        )
        with st.spinner(f"Channeling {author}..."):
            result = query_llm(final_prompt, api_key, api_endpoint, model_name)
        st.markdown(result)

def project_crossword_generator(api_key: str, api_endpoint: str, model_name: str):
    """
    Project Skeleton: Crossword Clue Generator.
    Students: Implement logic to generate both the word and the clue.
    """
    st.header("🧩 Crossword Clue Generator")
    st.write("Generate professional crossword clues for any topic.")

    topic = st.text_input("Topic (e.g., Space, Mythology, 80s Music)")
    num_clues = st.slider("Number of clues", 3, 10, 5)

    if st.button("Generate Clues"):
        # TCREI structured prompt (Skeleton for students)
        final_prompt = (
            f"### TASK\n"
            f"[YOUR INPUT HERE (Task: Generate crossword clues for '{topic}')]\n\n"
            f"### CONTEXT & ROLE\n"
            f"[YOUR INPUT HERE (Professional crossword setter persona)]\n\n"
            f"### REFERENCES\n"
            f"[YOUR INPUT HERE (Clue/Answer format examples)]\n\n"
            f"### EVALUATION CRITERIA\n"
            f"[YOUR INPUT HERE (Difficulty and accuracy rules)]"
        )
        with st.spinner("Creating puzzles..."):
            result = query_llm(final_prompt, api_key, api_endpoint, model_name)
        st.markdown(result)



@st.cache_data(ttl=3600)
def fetch_free_model_ids():
    """
    Fetches free model IDs from OpenRouter.
    """
    url = "https://openrouter.ai/api/v1/models"
    
    try:
        logger.info("Fetching model list from OpenRouter...")
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        
        # Filter for models where pricing is 0 or ID contains ':free'
        free_models = []
        for model in data.get("data", []):
            model_id = model.get("id", "")
            pricing = model.get("pricing", {})
            
            # pricing values can be strings or numbers
            is_free_price = str(pricing.get("prompt")) == "0" and str(pricing.get("completion")) == "0"
            if ":free" in model_id or is_free_price:
                free_models.append(model_id)
        
        return sorted(free_models)

    except Exception as e:
        logger.error(f"Failed to fetch models: {e}")
        return []




def main():
    # Set the browser tab title
    st.set_page_config(
        page_title=f"{CLASS_NAME} students and the Krikri LLM", 
        layout="wide"
    )
    
    # Define available projects & utilities
    project_modules = {
        "Concept Explainer": project_concept_explainer,
        "🎬 Guess the Movie": project_guess_the_movie,
        "✍️ Style Mimicry": project_style_mimic,
        "🧩 Crossword Clues": project_crossword_generator,
    }

    # Retrieve Secrets
    # These variables hold the *actual* credentials
    actual_api_key = ""
    actual_endpoint = ""
    credentials_loaded = False
    
    if "LLM_CREDENTIALS" in st.secrets:
        try:
            actual_api_key = st.secrets["LLM_CREDENTIALS"]["OPENAI_API_KEY"]
            actual_endpoint = st.secrets["LLM_CREDENTIALS"]["OPENAI_BASE_URL"]
            credentials_loaded = True
        except KeyError:
            logger.warning("Secrets found but keys are missing.")

    with st.sidebar:
        # --- BRANDING SECTION ---
        st.title(f"{CLASS_NAME} students playing with LLMs")
        
        # logo_path = None #Path("logo.jpg")
        # target_url = "https://chat.ilsp.gr"

        # if logo_path.exists():
        #     try:
        #         with open(logo_path, "rb") as f:
        #             img_bytes = f.read()
        #         encoded = base64.b64encode(img_bytes).decode()
                
        #         # Clickable Logo
        #         html_code = f'''
        #             <a href="{target_url}" target="_blank">
        #                 <img src="data:image/jpeg;base64,{encoded}" width="150" style="margin-top: 10px; margin-bottom: 10px;">
        #             </a>
        #         '''
        #         st.markdown(html_code, unsafe_allow_html=True)
        #     except Exception as e:
        #         logger.error(f"Failed to process logo image: {e}")
        
        # # URL Link below the logo
        # st.markdown(f"[{target_url}]({target_url})")

        st.divider()
        
        # --- APP SELECTOR ---
        st.subheader("Select App")
        selection = st.radio("Available Tools:", list(project_modules.keys()))
        
        st.divider()
        
    # Model Selection & Configuration in Sidebar
    with st.sidebar:
        with st.expander("Configuration", expanded=not credentials_loaded):
            if credentials_loaded:
                st.success("Credentials loaded from Secrets.")
            else:
                st.info("Running in manual mode.")

            api_key_input = st.text_input(
                "LLM API Key", 
                value="••••••••••••••••" if credentials_loaded else "", 
                type="password",
                disabled=credentials_loaded
            )
            
            endpoint_input = st.text_input(
                "LLM Endpoint URL", 
                value=actual_endpoint if credentials_loaded else "",
                disabled=credentials_loaded
            )

            # Determine the *final* credentials to pass to the function
            final_key = actual_api_key if credentials_loaded else api_key_input
            final_endpoint = actual_endpoint if credentials_loaded else endpoint_input

            # Dynamic Model Selection for OpenRouter
            if "openrouter" in final_endpoint.lower():
                available_models = fetch_free_model_ids()
                if not available_models:
                    available_models = [MODEL_NAME]
                
                # Ensure current MODEL_NAME is in the list
                if MODEL_NAME not in available_models:
                    available_models = [MODEL_NAME] + available_models

                selected_model = st.selectbox(
                    "Select Model",
                    options=available_models,
                    index=available_models.index(MODEL_NAME) if MODEL_NAME in available_models else 0
                )
            else:
                selected_model = st.text_input("Model Name", value=MODEL_NAME)
    
    # Execute Selected Project
    if selection in project_modules:
        try:
            project_modules[selection](final_key, final_endpoint, selected_model)
        except Exception as e:
            st.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
