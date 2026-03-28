import streamlit as st
import time

# Configuración de la página para que se vea profesional
st.set_page_config(
    page_title="Feliz Cumpleaños Tía Wisam",
    page_icon="💝",
    layout="wide"
)

# --- ESTILOS PERSONALIZADOS (CSS) ---
st.markdown("""
    <style>
    .main {
        background-color: #fff5f8;
    }
    .titulo-principal {
        font-family: 'Georgia', serif;
        color: #d81b60;
        text-align: center;
        font-size: 70px;
        font-weight: bold;
        padding-top: 20px;
    }
    .subtitulo {
        font-family: 'Arial', sans-serif;
        color: #ad1457;
        text-align: center;
        font-size: 25px;
        font-style: italic;
    }
    .texto-amor {
        font-size: 20px;
        line-height: 1.6;
        color: #4a4a4a;
        text-align: justify;
        background: white;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 10px 10px 30px rgba(0,0,0,0.05);
    }
    .poema-seccion {
        background-color: #fce4ec;
        padding: 50px;
        border-radius: 50px 0px 50px 0px;
        border-left: 10px solid #f06292;
        margin: 20px 0;
    }
    </style>
""", unsafe_allow_html=True)

# --- CABECERA ---
st.markdown('<p class="titulo-principal">¡Feliz Cumpleaños, Tía Wisam!</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitulo">Para la mujer más maravillosa, bella y única del mundo 💝</p>', unsafe_allow_html=True)

st.write("---")

# --- SECCIÓN 1: EL MENSAJE PRINCIPAL ---
col1, col2, col3 = st.columns([1, 6, 1])
with col2:
    st.markdown("""
    <div class="texto-amor">
        <h3>Querida Tía Wisam,</h3>
        <p>Hoy no es un día cualquiera, es el día en que celebramos tu vida. Quería crear este espacio especial 
        para decirte lo mucho que te amo. Eres una persona que ilumina cualquier lugar con solo estar presente, 
        y tu bondad no tiene límites.</p>
        <p>A través de esta página, quiero que siempre recuerdes que <b>siempre estaré ahí para ti</b>, en los 
        momentos de risas y en los retos. Eres un pilar fundamental en mi vida y mi cariño por ti es infinito.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("##")

# --- SECCIÓN 2: EL GRAN POEMA ---
st.markdown('<div class="poema-seccion">', unsafe_allow_html=True)
st.subheader("🌹 Un Poema para un Alma Radiante")

poema = """
En el jardín de la familia, tú eres la flor más bella,  
la que guía nuestros pasos como la más brillante estrella.  
Tía Wisam, de nombre dulce y corazón de oro,  
tenerte en mi vida es, sin duda, mi mayor tesoro.  

Tus palabras son calma, tu risa es melodía,  
transformas las penas en pura y total alegría.  
Hoy el cielo celebra un año más de tu luz,  
y yo agradezco al destino la bendición que eres tú.  

No importa la distancia, ni el tiempo que pase,  
mi amor por ti es un lazo que nada deshace.  
Prometo estar cerca, ser tu apoyo y tu aliento,  
en cada paso que des, en cada nuevo momento.  

¡Feliz cumpleaños, tía! Que la vida te devuelva  
toda la paz y el amor que tu alma siempre conserva.
"""
st.text(poema)
st.markdown('</div>', unsafe_allow_html=True)

# --- SECCIÓN 3: INTERACTIVIDAD ---
st.write("---")
st.header("✨ Sorpresas para ti")

tab1, tab2, tab3 = st.tabs(["🎈 Deseos", "📸 Recuerdos", "🎁 Tu Regalo Digital"])

with tab1:
    st.write("Haz clic en los botones para ver mensajes especiales:")
    if st.button("Mensaje de Salud"):
        st.info("¡Que este año esté lleno de vitalidad y energía infinita!")
    if st.button("Mensaje de Prosperidad"):
        st.success("¡Que el éxito y la abundancia te sigan en cada proyecto!")
    if st.button("Mensaje de Amor"):
        st.warning("¡Que nunca te falten los abrazos y el cariño de los que te rodean!")

with tab2:
    st.write("Aquí puedes imaginar una galería de fotos de nuestros mejores momentos.")
    # Si tienes fotos, puedes ponerlas aquí: st.image("mifoto.jpg")
    st.image("https://images.unsplash.com/photo-1513151233558-d860c5398176?w=800", caption="Celebrando la vida")

with tab3:
    st.write("Toca el corazón para recibir una lluvia de felicidad.")
    if st.button("💝 PRESIONA AQUÍ 💝"):
        st.balloons()
        st.snow()
        st.write("### ¡TE AMO INFINITAMENTE, TÍA WISAM!")

# --- FOOTER ---
st.write("---")
st.markdown("""
    <div style="text-align: center; color: #888;">
        Hecho con todo el amor del mundo por tu sobrino favorito • 2026
    </div>
""", unsafe_allow_html=True)
