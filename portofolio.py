import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd

st.set_page_config(
    page_title="aicha",  
    page_icon="🥰")



# Affichez votre nom complet, email, téléphone, adresse, et un titre (ex. : "Data Scientist", "Développeur Web", etc.)

st.title(":blue[Développement d’une application de portfolio avec Streamlit]")
st.write(" AISSATOU SARR")
st.subheader("Data Scientist |licence 1 developpement web mobile")
st.write("Email : sarraissatou98@gmail.com")
st.write("Téléphone : +221 78 303 20 12")
st.write("Adresse : yoff layenne")

# Ajoutez une image (ex. photo de vous ou avatar)

st.image("aicha laye.jpeg", width=200)

# Ajoutez une courte présentation (3 à 5 lignes).
st.write("""
Passionnée par le developpement web et la science des données, je combine mes compétences en programmation, bases de données et visualisation pour créer des solutions décisionnelles efficaces ,
c'est-à-dire des solutions intelligentes et efficaces, directement basées sur l'exploitation des données,.  
Faire "parler" les données pour aider à la prise de décision et créer de la valeur pour l'entreprise, et eaglement Concevoir,
créer et maintenir des sites web, des applications web, ou des interfaces utilisateurs.
""")

# Créez une liste ou un tableau de vos principales compétences (Python, SQL, Machine Learning, etc.).
st.write("### Compétences principales")
st.write("""
- Python (Pandas, NumPy)
- SQL (xampp,sqlplus)
- Business Intelligence :( Power BI)
- Développement Web : HTML, CSS, JavaScript, Streamlit
- Visualisation de données : Matplotlib, Seaborn
""")



st.write("### Compétences principales")
data = {
    "Compétence": [
        "Python",
        "SQL",
        "Business Intelligence",
        "Développement Web",
        "Visualisation de données",
        
    ],
    "Outils / Technologies": [
        "Pandas, NumPy",
        "xampp,sqlplus",
        "Power BI",
        "HTML, CSS,telwin, Streamlit",
        "Matplotlib, Seaborn",
       
    ]
}

df = pd.DataFrame(data)
st.table(df)

# Ajoutez au moins 2 projets avec une brève description.
# Possibilité d’ajouter un lien vers GitHub ou un notebook.
st.write("### Projet 1 : module analyse")
st.write("creation des series ,array,et dataframe")
st.write("[Lien GitHub](https://github.com/AISSATOU9/module_analyse)")
st.markdown('----')
st.write("### Projet 2 : module viz")
st.write("vizualisation des donées")
st.write("[Lien GitHub](https://github.com/AISSATOU9/exo2visualisation)")
