import streamlit as st

st.title("Tormented")
st.subheader("Gun game")
st.write("So you can be a good gamer")
st.write("This app will help you so you can be a good gamer")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "attempted" not in st.session_state:
    st.session_state.attempted = 0

if not st.session_state.logged_in:
    name = st.text_input("Enter your name")
    email = st.text_input("Enter your email")
    password = st.text_input("Enter your password")
    class_name = st.text_input("Enter your class")

    if st.button("start!"):
        if password == "0987654321":
            st.write("Game loading!")
            st.session_state.logged_in = True
            st.session_state.name = name
            st.session_state.class_name = class_name
        else:
            st.session_state.attempted += 1
            st.session_state.logged_in = False
            st.write(f"You have not been logged in Your attempts is{st.session_state.attempted}")


subject = st.selectbox(
                "Please choose your subject. ",
                ["free for all,teamdeath match"])
