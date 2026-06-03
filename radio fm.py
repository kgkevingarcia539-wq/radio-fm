import streamlit as st

st.set_page_config(layout="wide")
st.title("🎵 Explorador Musical Avanzado")

# Buscador interactivo
artista_buscado = st.text_input(
    "Busca tu artista favorito (Prueba con: Shakira, Daft Punk, Coldplay, Queen, Michael Jackson, Karol G, Bad Bunny, Luis Miguel, Bruno Mars, Dua Lipa, Metallica, Eminem):", 
    value="Shakira"
)

# --- SIMULACIÓN DE LA FUENTE 1: Datos de Perfil del Artista (AMPLIADA) ---
API_ARTISTAS = {
    "shakira": {"id": 105, "name": "Shakira", "nb_fan": 12450800, "genero": "Pop Latín / Rock"},
    "daft punk": {"id": 202, "name": "Daft Punk", "nb_fan": 8900420, "genero": "Electronic / House"},
    "coldplay": {"id": 309, "name": "Coldplay", "nb_fan": 15320000, "genero": "Alternative Rock / Pop"},
    "queen": {"id": 412, "name": "Queen", "nb_fan": 11450000, "genero": "Classic Rock"},
    "michael jackson": {"id": 555, "name": "Michael Jackson", "nb_fan": 18900000, "genero": "Pop / R&B"},
    "karol g": {"id": 601, "name": "Karol G", "nb_fan": 14200000, "genero": "Reggaeton / Urban Pop"},
    "bad bunny": {"id": 602, "name": "Bad Bunny", "nb_fan": 22400000, "genero": "Trap / Reggaeton"},
    "luis miguel": {"id": 603, "name": "Luis Miguel", "nb_fan": 9800000, "genero": "Bolero / Mariachi / Pop"},
    "bruno mars": {"id": 604, "name": "Bruno Mars", "nb_fan": 16500000, "genero": "Funk / Pop / Soul"},
    "dua lipa": {"id": 605, "name": "Dua Lipa", "nb_fan": 13800000, "genero": "Dance Pop / Nu-Disco"},
    "metallica": {"id": 606, "name": "Metallica", "nb_fan": 10200000, "genero": "Thrash Metal / Heavy Rock"},
    "eminem": {"id": 607, "name": "Eminem", "nb_fan": 17100000, "genero": "Hip Hop / Rap"}
}

# --- SIMULACIÓN DE LA FUENTE 2: Canciones Populares vinculadas por ID (AMPLIADA) ---
API_TOP_CANCIONES = {
    105: [
        {"title": "Hips Don't Lie", "duration": 218, "album": "Oral Fixation, Vol. 2"},
        {"title": "Waka Waka (This Time for Africa)", "duration": 202, "album": "Listen Up!"},
        {"title": "Whenever, Wherever", "duration": 196, "album": "Laundry Service"},
        {"title": "Antologia", "duration": 251, "album": "Pies Descalzos"}
    ],
    202: [
        {"title": "Get Lucky", "duration": 249, "album": "Random Access Memories"},
        {"title": "One More Time", "duration": 320, "album": "Discovery"},
        {"title": "Harder, Better, Faster, Stronger", "duration": 224, "album": "Discovery"},
        {"title": "Instant Crush", "duration": 337, "album": "Random Access Memories"}
    ],
    309: [
        {"title": "Viva la Vida", "duration": 242, "album": "Viva la Vida or Death and All His Friends"},
        {"title": "Yellow", "duration": 269, "album": "Parachutes"},
        {"title": "The Scientist", "duration": 309, "album": "A Rush of Blood to the Head"},
        {"title": "Fix You", "duration": 295, "album": "X&Y"}
    ],
    412: [
        {"title": "Bohemian Rhapsody", "duration": 355, "album": "A Night at the Opera"},
        {"title": "Don't Stop Me Now", "duration": 209, "album": "Jazz"},
        {"title": "Another One Bites the Dust", "duration": 215, "album": "The Game"},
        {"title": "Under Pressure", "duration": 242, "album": "Hot Space"}
    ],
    555: [
        {"title": "Billie Jean", "duration": 294, "album": "Thriller"},
        {"title": "Beat It", "duration": 258, "album": "Thriller"},
        {"title": "Smooth Criminal", "duration": 257, "album": "Bad"},
        {"title": "Thriller", "duration": 357, "album": "Thriller"}
    ],
    601: [
        {"title": "TQG", "duration": 199, "album": "Mañana Será Bonito"},
        {"title": "PROVENZA", "duration": 210, "album": "Mañana Será Bonito"},
        {"title": "Tusa", "duration": 200, "album": "KG0516"},
        {"title": "Amargura", "duration": 170, "album": "Mañana Será Bonito"}
    ],
    602: [
        {"title": "Monaco", "duration": 267, "album": "Nadie Sabe Lo Que Va a Pasar Mañana"},
        {"title": "Tití Me Preguntó", "duration": 243, "album": "Un Verano Sin Ti"},
        {"title": "Me Porto Bonito", "duration": 178, "album": "Un Verano Sin Ti"},
        {"title": "Dakiti", "duration": 205, "album": "El Último Tour Del Mundo"}
    ],
    603: [
        {"title": "Ahora Te Puedes Marchar", "duration": 193, "album": "Soy Como Quiero Ser"},
        {"title": "La Incondicional", "duration": 266, "album": "Busca una Mujer"},
        {"title": "Hasta Que Me Olvides", "duration": 280, "album": "Aries"},
        {"title": "Culpable o No", "duration": 236, "album": "Busca una Mujer"}
    ],
    604: [
        {"title": "Uptown Funk", "duration": 270, "album": "Uptown Special"},
        {"title": "Just the Way You Are", "duration": 220, "album": "Doo-Wops & Hooligans"},
        {"title": "24K Magic", "duration": 226, "album": "24K Magic"},
        {"title": "Locked Out of Heaven", "duration": 233, "album": "Unorthodox Jukebox"}
    ],
    605: [
        {"title": "Levitating", "duration": 203, "album": "Future Nostalgia"},
        {"title": "Don't Start Now", "duration": 183, "album": "Future Nostalgia"},
        {"title": "Houdini", "duration": 185, "album": "Radical Optimism"},
        {"title": "New Rules", "duration": 209, "album": "Dua Lipa"}
    ],
    606: [
        {"title": "Enter Sandman", "duration": 331, "album": "Metallica (The Black Album)"},
        {"title": "Master of Puppets", "duration": 515, "album": "Master of Puppets"},
        {"title": "Nothing Else Matters", "duration": 388, "album": "Metallica (The Black Album)"},
        {"title": "One", "duration": 447, "album": "...And Justice for All"}
    ],
    607: [
        {"title": "Lose Yourself", "duration": 326, "album": "8 Mile Soundtrack"},
        {"title": "Without Me", "duration": 290, "album": "The Eminem Show"},
        {"title": "The Real Slim Shady", "duration": 284, "album": "The Marshall Mathers LP"},
        {"title": "Mockingbird", "duration": 251, "album": "Encore"}
    ]
}

# --- DISEÑO VECTORIAL DE DISCOS (SVG) ---
def generar_tarjeta_vinilo(genero):
    return f"""
    <svg width="100%" height="240" style="background: linear-gradient(135deg, #1e1e2f, #0f0f1a); border-radius: 12px; border: 2px solid #3e3e5e;">
        <circle cx="50%" cy="45%" r="75" fill="#111" stroke="#333" stroke-width="3"/>
        <circle cx="50%" cy="45%" r="60" fill="none" stroke="#222" stroke-width="1" stroke-dasharray="5,5"/>
        <circle cx="50%" cy="45%" r="45" fill="none" stroke="#222" stroke-width="1"/>
        <circle cx="50%" cy="45%" r="25" fill="#ff4b4b"/>
        <circle cx="50%" cy="45%" r="5" fill="#0f0f1a"/>
        <rect y="195" width="100%" height="45" fill="rgba(255,255,255,0.05)"/>
        <text x="50%" y="222" dominant-baseline="middle" text-anchor="middle" fill="#00ffcc" font-family="sans-serif" font-weight="bold" font-size="14">🎵 GÉNERO: {genero}</text>
    </svg>
    """

if artista_buscado:
    nombre_clave = artista_buscado.strip().lower()

    if nombre_clave in API_ARTISTAS:
        st.write("---")
        
        perfil = API_ARTISTAS[nombre_clave]
        artista_id = perfil["id"]
        canciones_populares = API_TOP_CANCIONES.get(artista_id, [])

        col1, col2 = st.columns([1, 1.4])

        with col1:
            st.header(perfil["name"])
            st.markdown(generar_tarjeta_vinilo(perfil["genero"]), unsafe_allow_html=True)
            st.write("")
            
            seguidores_formateados = f"{perfil['nb_fan']:,}"
            st.metric(label="👥 Oyentes estimados", value=seguidores_formateados)

        with col2:
            st.subheader("🔥 Canciones más populares (Top Tracks)")
            st.caption("Estructura enlazada mediante el ID único del artista en el JSON")
            st.write("")

            for i, cancion in enumerate(canciones_populares, 1):
                duracion_min = cancion["duration"] // 60
                duracion_seg = cancion["duration"] % 60
                
                with st.container():
                    st.markdown(f"#### {i}. {cancion['title']}")
                    st.markdown(f"📀 *Álbum:* {cancion['album']} | ⏱️ *Duración:* {duracion_min}:{duracion_seg:02d}")
                    st.write("---")
    else:
        st.error("Artista no disponible. Introduce un nombre válido de la lista extendida.")
