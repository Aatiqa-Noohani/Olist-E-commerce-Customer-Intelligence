
import mysql.connector
import streamlit as st


def get_connection():

    try:
        connection = mysql.connector.connect(
            host=st.secrets["mysql"]["host"],
            user=st.secrets["mysql"]["user"],
            password=st.secrets["mysql"]["password"],
            database=st.secrets["mysql"]["database"]
        )

        if connection.is_connected():
            return connection

    except mysql.connector.Error as error:
        st.error(f"MySQL connection failed: {error}")
        return None

    except Exception as error:
        st.error(f"Configuration error: {error}")
        return None
