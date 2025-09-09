import streamlit as st
from hiring_assistant.conversation_manager import ConversationManager

def run_streamlit_app():
    st.set_page_config(page_title="TalentScout Hiring Assistant", page_icon="🤖")

    # Initialize critical session state variables
    if 'conversation' not in st.session_state:
        st.session_state.conversation = []
    if 'candidate_data' not in st.session_state:
        st.session_state.candidate_data = {
            "full_name": "",
            "email": "",
            "phone": "",
            "years_experience": 0,
            "desired_positions": "",
            "location": "",
            "tech_stack": []
        }
    if 'stage' not in st.session_state:
        st.session_state.stage = 'greet'

    cm = ConversationManager()

    st.title("🤖 TalentScout Hiring Assistant")
    chat_placeholder = st.empty()

    def display_conversation():
        for sender, msg in st.session_state.conversation:
            if sender == "bot":
                st.markdown(f"**TalentScout:** {msg}")
            else:
                st.markdown(f"**You:** {msg}")

    if st.session_state.stage == 'greet':
        greeting = cm.greet()
        st.session_state.conversation.append(("bot", greeting))
        st.session_state.stage = 'gather_info'
        st.experimental_rerun()

    elif st.session_state.stage == 'gather_info':
        st.header("Tell us about yourself")

        with st.form(key='info_form', clear_on_submit=False):
            full_name = st.text_input("Full Name", key="full_name")
            email = st.text_input("Email Address", key="email")
            phone = st.text_input("Phone Number", key="phone")
            years_exp = st.number_input("Years of Experience", min_value=0, max_value=50,
                                        key="years_experience")
            desired_positions = st.text_input("Desired Position(s)", key="desired_positions")
            location = st.text_input("Current Location", key="location")
            submit_info = st.form_submit_button("Submit")

        if submit_info:
            # Save to session
            for field in ["full_name", "email", "phone", "years_experience", "desired_positions", "location"]:
                st.session_state.candidate_data[field] = st.session_state[field]

            summary = (
                f"My name is {st.session_state.candidate_data['full_name']}, email is "
                f"{st.session_state.candidate_data['email']}, phone {st.session_state.candidate_data['phone']}, "
                f"{st.session_state.candidate_data['years_experience']} years of experience, applying for "
                f"{st.session_state.candidate_data['desired_positions']}, located in "
                f"{st.session_state.candidate_data['location']}."
            )
            st.session_state.conversation.append(("user", summary))
            response = cm.gather_candidate_info(st.session_state.candidate_data)
            st.session_state.conversation.append(("bot", response))
            st.session_state.stage = 'gather_tech'
            st.experimental_rerun()

    elif st.session_state.stage == 'gather_tech':
        st.header("Tell us about your tech stack")

        with st.form(key='tech_form', clear_on_submit=False):
            tech_input = st.text_area(
                "List languages/frameworks/databases/tools you're proficient in (comma-separated)",
                key="tech_stack_text"
            )
            submit_tech = st.form_submit_button("Submit Tech Stack")

        if submit_tech:
            tech_list = [t.strip() for t in st.session_state.tech_stack_text.split(",") if t.strip()]
            st.session_state.candidate_data["tech_stack"] = tech_list
            st.session_state.conversation.append(("user", f"My tech stack: {', '.join(tech_list)}"))
            questions = cm.generate_tech_questions(tech_list)

            formatted = ""
            for tech, qs in questions.items():
                formatted += f"**{tech} Questions:**\n"
                for i, q in enumerate(qs, 1):
                    formatted += f"{i}. {q}\n"
                formatted += "\n"

            st.session_state.conversation.append(("bot", formatted.strip()))
            st.session_state.stage = 'end'
            st.experimental_rerun()

    elif st.session_state.stage == 'end':
        st.header("Thank you!")
        thanks = cm.end_conversation()
        st.session_state.conversation.append(("bot", thanks))
        st.markdown("### Conversation Summary:")
        display_conversation()
        st.write("You can close this window or restart the app to start a new conversation.")

    if st.session_state.stage != 'greet':
        chat_placeholder.markdown("### Conversation:")
        display_conversation()

