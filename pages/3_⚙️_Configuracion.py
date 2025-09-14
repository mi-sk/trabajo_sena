import streamlit as st

st.title("⚙️ Configuración")
st.write("Aquí puedes ajustar las preferencias de la aplicación.")

st.subheader("Tema de la interfaz")
tema = st.radio(
    "Elige un tema:",
    ["Claro", "Oscuro", "Automático"]
)

st.subheader("Notificaciones")
notif = st.checkbox("Activar notificaciones")

st.subheader("Usuario")
nombre = st.text_input("Ingresa tu nombre")
email = st.text_input("Correo electrónico")

if st.button("Guardar configuración"):
    st.success(f"Configuración guardada para {nombre if nombre else 'usuario'}")