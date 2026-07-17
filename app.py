import streamlit as st
import pandas as pd

st.title("📝 User Registration Form")

# Create a form
with st.form("user_form"):

    username = st.text_input("Username")
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    phone = st.text_input("Phone Number")
    email = st.text_input("Email Address")

    submit = st.form_submit_button("Submit")

# Display data after submission
if submit:
    if username and first_name and last_name and phone and email:

        user_data = {
            "Username": username,
            "First Name": first_name,
            "Last Name": last_name,
            "Phone Number": phone,
            "Email": email
        }

        st.success("Form Submitted Successfully!")

        st.subheader("User Details")
        st.write(user_data)

        # Display as a table
        df = pd.DataFrame([user_data])
        st.dataframe(df, use_container_width=True)

    else:
        st.error("Please fill all the fields.")




    
    


