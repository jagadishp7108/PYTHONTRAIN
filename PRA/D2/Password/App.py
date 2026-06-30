import streamlit as st

st.title("Password Analyser")

password=st.text_input("Enter the password",type="password")

# st.button("Validate")
if st.button("Validate"):
    upper=lower=digit=special=False

    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True

    if len(password)>=8 and upper and lower and digit and special:
        st.success("Strong password..Thank you!")

    else:
        st.error("Invalid Password!")
        
        if len(password)<8:
            st.write("Password must contain at least 8 chars")
        if not upper:
            st.write("Must contain a UpperCase")
        if not lower:
            st.write("Must contain a lowerCase")
        if not digit:
            st.write("Must Contain Digit")
        if not special:
            st.write("Must Contain special")