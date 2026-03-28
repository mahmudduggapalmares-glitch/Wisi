import streamlit as st

# Configuración de la página
st.set_page_config(page_title="Cumpleaños de Tía Wisam", layout="wide")

# Estilo personalizado (CSS)
st.markdown("""
    <style>
    .big-title {
        font-size: 60px;
        color: #FF69B4;
        text-align: center;
        font-family: 'Georgia', serif;
    }
    .poem-box {
        background-color: #FFF0F5;
        padding: 30px;
        border-radius: 15px;
        border-left: 5px solid #FF69B4;
    }
    </style>
""", unsafe_allow_html=True)

# Contenido
st.markdown('<p class="big-title">¡Feliz Cumpleaños, Tía Wisam!</p>', unsafe_allow_html=True)

st.write("---")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Un poema para ti")
    st.markdown("""
    <div class="poem-box">
    En el jardín de la vida, una flor destaca,<br>
    con su luz y su risa, el alma ataca.<br>
    Tía Wisam, faro de bondad y alegría,<br>
    que cada instante sea un día de poesía.
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.subheader("Deseos especiales")
    st.write("¡Que este nuevo año venga lleno de salud, amor y momentos increíbles!")
    if st.button("Haz clic para una sorpresa"):
        st.balloons()
        st.success("¡Te queremos muchísimo!")

# Puedes agregar más secciones abajo
st.write("---")
st.image("tu_imagen_aqui.jpg", caption="Un momento inolvidable")

