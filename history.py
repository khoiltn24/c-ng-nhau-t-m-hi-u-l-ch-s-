
import streamlit as st
import pandas as pd
from datetime import datetime

# ==========================================
# 1. CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="HISTORY EXPLORER",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. CSS - WEBSITE DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;600;700&family=Crimson+Text:wght@400;600;700&display=swap');

.stApp {
    background-color: #111315;
    color: #E8DFC9;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #D6B779 !important;
}

p, li, label {
    font-family: 'Crimson Text', serif;
    font-size: 18px;
}

[data-testid="stSidebar"] {
    background-color: #1B1D1E;
    border-right: 1px solid #665337;
}

.hero {
    padding: 55px 35px;
    background: linear-gradient(90deg,
        rgba(0,0,0,.92), rgba(0,0,0,.35)),
        url("https://images.unsplash.com/photo-1461360370896-922624d12aa1");
    background-size: cover;
    background-position: center;
    border: 1px solid #8C7045;
    border-radius: 8px;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 46px !important;
    color: #E6C78B !important;
}

.hero p {
    font-size: 21px;
    color: #E8DFC9;
}

.info-card {
    background: #202326;
    border: 1px solid #625237;
    padding: 18px;
    border-radius: 8px;
    margin-bottom: 12px;
}

.small-label {
    color: #BFA36D;
    font-size: 13px;
    letter-spacing: 2px;
}

div[data-testid="stMetric"] {
    background: #202326;
    padding: 15px;
    border: 1px solid #625237;
    border-radius: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #D6B779;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. HISTORICAL DATABASE
# ==========================================

HISTORY = {
    "Ancient Rome (27 BC – 476 AD)": {
        "period": "27 BC – 476 AD",
        "civilization": "Roman Empire",
        "description": """
The Roman Empire was one of the most powerful civilizations
in ancient history. It controlled large territories across
Europe, North Africa and the Middle East.

Rome developed advanced roads, architecture, law,
military organization and political institutions.
        """,
        "politics": """
- 27 BC: Augustus became the first Roman Emperor.
- The Empire expanded through military conquest.
- The Senate remained an important political institution,
  although emperors held the greatest power.
- The Empire was divided into Western and Eastern regions
  in the late 4th century.
- 476 AD: The Western Roman Empire collapsed.
        """,
        "countries": [
            ["Roman Empire", "Italy / Mediterranean", "Emperor"],
            ["Parthian Empire", "Persia", "King of Kings"],
            ["Han Dynasty", "China", "Emperor"],
            ["Kushan Empire", "Central and South Asia", "King"]
        ],
        "military": """
The Roman military was famous for its discipline,
organization and engineering.

Important military units:
- Legionaries: professional heavy infantry.
- Auxiliaries: troops recruited from conquered territories.
- Cavalry: used for reconnaissance and combat.
- Engineers: built roads, bridges and siege equipment.

Roman soldiers used formations such as the testudo,
a shield formation designed to protect soldiers.
        """,
        "weapons": [
            ["Gladius", "Short sword used by Roman infantry."],
            ["Pilum", "Heavy throwing spear designed to disrupt shields."],
            ["Scutum", "Large rectangular shield."],
            ["Ballista", "Mechanical siege weapon."],
            ["Onager", "Stone-throwing siege machine."]
        ],
        "wars": [
            ["Punic Wars", "264–146 BC", "Rome vs Carthage"],
            ["Gallic Wars", "58–50 BC", "Rome vs Gallic tribes"],
            ["Trajan's Dacian Wars", "101–106 AD", "Rome vs Dacia"],
            ["Marcomannic Wars", "166–180 AD", "Rome vs Germanic tribes"]
        ],
        "art": """
Roman art combined Greek influences with its own traditions.

- Architecture: Colosseum, Pantheon and aqueducts.
- Sculpture: realistic portraits of emperors.
- Painting: frescoes in Pompeii.
- Literature: works by Virgil, Ovid and Cicero.
- Engineering: roads, baths and monumental buildings.
        """,
        "life": """
Roman society included senators, wealthy citizens,
merchants, artisans, soldiers, farmers and enslaved people.

Daily life varied greatly depending on social class.

People visited public baths, markets, theatres
and amphitheatres. Bread, olive oil and wine
were important parts of Roman diets.
        """,
        "map": "https://upload.wikimedia.org/wikipedia/commons/2/2e/Roman_Empire_125.svg",
        "cover": "https://images.unsplash.com/photo-1552832230-c0197dd311b5",
        "art_image": "https://images.unsplash.com/photo-1590736969955-71cc94901144",
        "weapons_image": "https://images.unsplash.com/photo-1599708153386-62bf7f0357f4"
    },

    "Medieval Europe (500 – 1500)": {
        "period": "500 – 1500 AD",
        "civilization": "Medieval Europe",
        "description": """
Medieval Europe was shaped by feudalism, Christianity,
monarchies, trade and military conflicts.

Castles, knights and the Catholic Church played
important roles in European society.
        """,
        "politics": """
- Feudalism shaped political and social relationships.
- Kings depended on nobles and local lords.
- The Catholic Church held enormous political influence.
- The Byzantine Empire continued the Roman tradition.
- The Crusades connected Europe with the Middle East.
- The Hundred Years' War weakened the French and English
  monarchies before the rise of stronger states.
        """,
        "countries": [
            ["Kingdom of France", "Western Europe", "Monarchy"],
            ["Kingdom of England", "British Isles", "Monarchy"],
            ["Holy Roman Empire", "Central Europe", "Elective monarchy"],
            ["Byzantine Empire", "Eastern Mediterranean", "Emperor"],
            ["Abbasid Caliphate", "Middle East", "Caliph"]
        ],
        "military": """
Medieval warfare relied on infantry, cavalry,
fortifications and siege warfare.

Important military forces:
- Knights: heavily armored mounted warriors.
- Archers: used bows and longbows.
- Crossbowmen: operated powerful crossbows.
- Infantry: spearmen, swordsmen and militia.
- Siege engineers: operated trebuchets and siege towers.

Castles were essential defensive structures.
        """,
        "weapons": [
            ["Longsword", "A versatile European sword."],
            ["Longbow", "Powerful bow used by English archers."],
            ["Crossbow", "Mechanical weapon with strong penetrating power."],
            ["Lance", "Weapon used by mounted knights."],
            ["Trebuchet", "Large siege engine used to attack fortifications."]
        ],
        "wars": [
            ["First Crusade", "1096–1099", "European Crusaders vs Muslim forces"],
            ["Hundred Years' War", "1337–1453", "England vs France"],
            ["War of the Roses", "1455–1487", "Lancaster vs York"],
            ["Mongol Invasions of Europe", "13th century", "Mongol Empire vs European states"]
        ],
        "art": """
Medieval art was strongly influenced by religion.

- Romanesque architecture: thick walls and rounded arches.
- Gothic architecture: pointed arches and stained glass.
- Illuminated manuscripts: decorated religious books.
- Religious paintings and sculptures.
- Music: Gregorian chants and medieval instruments.
        """,
        "life": """
Most people lived in rural villages and worked in agriculture.

Society was divided into different social classes:
monarchs, nobles, clergy, merchants and peasants.

Markets, fairs and religious festivals were important
parts of everyday life.
        """,
        "map": "https://upload.wikimedia.org/wikipedia/commons/4/4d/Europe_1000_map.png",
        "cover": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23",
        "art_image": "https://images.unsplash.com/photo-1577083552431-6e5fd01aa342",
        "weapons_image": "https://images.unsplash.com/photo-1599708153386-62bf7f0357f4"
    },

    "Renaissance (1400 – 1600)": {
        "period": "1400 – 1600 AD",
        "civilization": "European Renaissance",
        "description": """
The Renaissance was a period of major cultural,
scientific and artistic transformation in Europe.

It began in Italian city-states and spread
to other parts of Europe.
        """,
        "politics": """
- Italian city-states such as Florence, Venice and Milan
  became important political and economic centers.
- Powerful families such as the Medici influenced politics.
- European monarchies gradually strengthened.
- The Protestant Reformation challenged the authority
  of the Catholic Church.
- European maritime exploration expanded overseas.
        """,
        "countries": [
            ["Republic of Venice", "Italy", "Republic"],
            ["Florence", "Italy", "Republic / Medici rule"],
            ["Kingdom of France", "Western Europe", "Monarchy"],
            ["Kingdom of England", "British Isles", "Monarchy"],
            ["Ottoman Empire", "Anatolia / Southeast Europe", "Sultanate"]
        ],
        "military": """
This period saw important changes in warfare.

- Gunpowder weapons became increasingly important.
- Cannons transformed siege warfare.
- Pike formations were used by infantry.
- Professional armies became more common.
- Naval technology improved during overseas exploration.
        """,
        "weapons": [
            ["Arquebus", "An early shoulder-fired firearm."],
            ["Matchlock Musket", "An early firearm using a match ignition system."],
            ["Cannon", "Artillery used against fortifications and armies."],
            ["Pike", "Long spear used in infantry formations."],
            ["Early naval guns", "Cannons mounted on ships."]
        ],
        "wars": [
            ["Italian Wars", "1494–1559", "France vs Spain and Italian states"],
            ["Ottoman–Venetian Wars", "15th–16th centuries", "Ottoman Empire vs Venice"],
            ["German Peasants' War", "1524–1525", "Peasant forces vs German authorities"],
            ["Dutch Revolt", "1568–1648", "Dutch rebels vs Spanish Habsburg rule"]
        ],
        "art": """
The Renaissance changed European art and intellectual life.

Important figures:
- Leonardo da Vinci: painting and scientific studies.
- Michelangelo: sculpture and fresco painting.
- Raphael: Renaissance painting.
- Donatello: sculpture.
- Brunelleschi: architecture.

Humanism encouraged the study of classical knowledge.
        """,
        "life": """
Trade and urban life expanded in many European cities.

Merchants and bankers became increasingly influential.
Printing technology helped spread books and ideas.

Fashion, education, scientific investigation
and international exploration developed rapidly.
        """,
        "map": "https://upload.wikimedia.org/wikipedia/commons/6/6b/Italy_1494.svg",
        "cover": "https://images.unsplash.com/photo-1579783902614-a3fb3927b6a5",
        "art_image": "https://images.unsplash.com/photo-1577083552431-6e5fd01aa342",
        "weapons_image": "https://images.unsplash.com/photo-1599708153386-62bf7f0357f4"
    }
}

# ==========================================
# 4. SIDEBAR
# ==========================================

st.sidebar.markdown("# 🏛️ HISTORY")
st.sidebar.caption("EXPLORE THE PAST")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Historical Periods",
        "Countries & Politics",
        "Military & Weapons",
        "Wars & Conflicts",
        "Art & Culture",
        "Daily Life"
    ]
)

st.sidebar.markdown("---")

selected_period = st.sidebar.selectbox(
    "SELECT HISTORICAL PERIOD",
    list(HISTORY.keys())
)

data = HISTORY[selected_period]

st.sidebar.markdown("---")
st.sidebar.caption("HISTORY EXPLORER v1.0")
st.sidebar.caption("An interactive journey through time.")

# ==========================================
# 5. REUSABLE FUNCTIONS
# ==========================================

def section_title(title, subtitle=None):
    st.markdown(f"## {title}")
    if subtitle:
        st.caption(subtitle)

def display_image(url, caption, width=None):
    try:
        st.image(url, caption=caption, width=width)
    except Exception:
        st.info("Image unavailable. Please check the image URL.")

def display_weapons(items):
    for name, description in items:
        with st.expander(name):
            st.write(description)

def display_wars(items):
    df = pd.DataFrame(
        items,
        columns=["Conflict", "Period", "Participants"]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

def display_countries(items):
    df = pd.DataFrame(
        items,
        columns=["Country / State", "Region", "Political System"]
    )
    st.dataframe(df, use_container_width=True, hide_index=True)

# ==========================================
# 6. HOME PAGE
# ==========================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <p class="small-label">A JOURNEY THROUGH HUMAN CIVILIZATION</p>
        <h1>HISTORY EXPLORER</h1>
        <p>Discover Empires, Wars, Weapons, Politics and Culture.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    Welcome to History Explorer.

    Explore the rise and fall of civilizations,
    the development of military technology,
    political systems, cultural achievements
    and the everyday lives of people throughout history.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Historical periods", len(HISTORY))
    col2.metric("Main research topics", 6)
    col3.metric("Explore history", "∞")

    st.markdown("---")
    section_title("FEATURED HISTORICAL PERIOD")

    display_image(data["cover"], data["civilization"])

    st.markdown(f"### {selected_period}")
    st.write(data["description"])

    st.markdown("---")
    section_title("EXPLORE HISTORY")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("### 🗺️ Geography")
        st.write("Explore historical territories, countries and capitals.")

    with c2:
        st.markdown("### ⚔️ Warfare")
        st.write("Discover armies, weapons, tactics and famous battles.")

    with c3:
        st.markdown("### 🎨 Culture")
        st.write("Explore art, architecture, beliefs and daily life.")

# ==========================================
# 7. HISTORICAL PERIODS
# ==========================================

elif page == "Historical Periods":

    section_title("HISTORICAL PERIODS", "Explore civilizations and historical developments.")

    for name, item in HISTORY.items():
        with st.expander(name, expanded=(name == selected_period)):
            display_image(item["cover"], item["civilization"])
            st.write(item["description"])
            st.write("**Historical timeline:**", item["period"])

# ==========================================
# 8. COUNTRIES & POLITICS
# ==========================================

elif page == "Countries & Politics":

    section_title("COUNTRIES & POLITICS")

    st.write(data["politics"])

    st.markdown("---")
    section_title("IMPORTANT COUNTRIES AND EMPIRES")

    display_countries(data["countries"])

    st.markdown("---")
    section_title("HISTORICAL MAP")

    st.info(
        "Historical map reference. Borders and territorial control "
        "must be interpreted according to the selected date."
    )

    display_image(data["map"], f"Historical map: {selected_period}")

# ==========================================
# 9. MILITARY & WEAPONS
# ==========================================

elif page == "Military & Weapons":

    section_title("MILITARY AND WEAPONS")

    st.markdown("### Military organization")
    st.write(data["military"])

    st.markdown("---")
    section_title("WEAPONS AND MILITARY TECHNOLOGY")

    display_image(data["weapons_image"], "Historical weapons reference")

    display_weapons(data["weapons"])

# ==========================================
# 10. WARS & CONFLICTS
# ==========================================

elif page == "Wars & Conflicts":

    section_title("WARS AND CONFLICTS")

    st.write(
        "Explore the major military conflicts and political "
        "struggles of this historical period."
    )

    display_wars(data["wars"])

    st.markdown("---")
    section_title("UNDERSTANDING HISTORICAL WARS")

    st.markdown("""
    Every major conflict can be studied through five questions:

    1. **Causes:** Why did the conflict begin?
    2. **Participants:** Which states and military forces were involved?
    3. **Military strategy:** What tactics and weapons were used?
    4. **Outcome:** Who won, lost or reached an agreement?
    5. **Consequences:** How did the conflict change history?
    """)

# ==========================================
# 11. ART & CULTURE
# ==========================================

elif page == "Art & Culture":

    section_title("ART, ARCHITECTURE AND CULTURE")

    st.write(data["art"])

    display_image(data["art_image"], "Historical art and architecture")

    st.markdown("---")
    section_title("CULTURAL DEVELOPMENT")

    st.markdown("""
    Historical art reflects the political, religious,
    economic and social conditions of its time.

    Art can help us understand how people viewed
    the world, expressed their beliefs and represented power.
    """)

# ==========================================
# 12. DAILY LIFE
# ==========================================

elif page == "Daily Life":

    section_title("DAILY LIFE IN HISTORY")

    st.write(data["life"])

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏠 Housing and society")
        st.write(
            "Study social classes, housing, family structures "
            "and the differences between rich and poor."
        )

    with col2:
        st.markdown("### 🍞 Food and clothing")
        st.write(
            "Explore food, clothing, trade, occupations "
            "and everyday customs."
        )

    st.markdown("---")
    section_title("A GLIMPSE INTO THE PAST")

    display_image(data["cover"], "Historical civilization")

# ==========================================
# 13. FOOTER
# ==========================================

st.markdown("---")

st.markdown("""
<div style="text-align:center; padding:20px; color:#BFA36D;">
    <h3>HISTORY EXPLORER</h3>
    <p>Understand the past. Explore the present. Imagine the future.</p>
    <p>Educational Historical Research Project</p>
</div>
""", unsafe_allow_html=True)
