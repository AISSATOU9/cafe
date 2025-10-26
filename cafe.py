import streamlit as st
import pandas as pd
from streamlit_option_menu import option_menu
import time # Ajout pour simuler le traitement après soumission

# --- Configuration de la Page ---
st.set_page_config(
    page_title="Collecte de Données des vendeurs de  Café ",
    page_icon="☕")

# --- Titre et Description ---
st.title("☕ Application de Collecte de Données sur les Vendeurs de Café Touba")
st.markdown("---")

# --- Initialisation de la Session (pour stocker les données) ---
if 'donnees_cafe' not in st.session_state:
    st.session_state.donnees_cafe = []

# --- Formulaire de Saisie ---
with st.form(key='formulaire_vendeur'):
    st.header("1. Données Qualitatives")
    st.markdown("Entrez les informations descriptives du point de vente.")

    # 1.1 Données d'Identification
    col1, col2 = st.columns(2)
    with col1:
        nom_vendeur = st.text_input("👤 Nom du Vendeur / Surnom")
    with col2:
        localisation = st.text_input("📍 Localisation (Ex: Quartier, Rue)")

    # 1.2 Contexte du Point de Vente
    type_point_vente = st.selectbox(
        "🏬 Type de Point de Vente",
        options=["Kiosque/Étal fixe", "Ambulant (Pousse-pousse/Vélo)", "Installation temporaire (Table)"]
 
    )

    experience_vendeur = st.slider(
        "⏳ Expérience du Vendeur (Années)",
        min_value=0, max_value=40, value=5, step=1
    )
    
    st.markdown("---")

    st.header("2. Données Quantitatives (Finances et Activité)")
    st.markdown("Entrez les informations mesurables de l'activité.")

    col3, col4 = st.columns(2)
    with col3:
        age_vendeur = st.number_input(
            "🎂 Âge du Vendeur (Années)",
            min_value=15, max_value=100, value=30, step=1
        )
    with col4:
        prix_vente = st.number_input(
            "💰 Prix de Vente par Tasse (FCFA)",
            min_value=50, max_value=500, value=100, step=50
            
        )

    col5, col6 = st.columns(2)
    with col5:
        clients_par_jour = st.number_input(
            "🧑‍🤝‍🧑 Nombre de Clients par Jour (Estimé)",
            min_value=0, max_value=1000, value=150, step=10
          
        )
    with col6:
        chiffre_affaires_estime = st.number_input(
            "📈 Chiffre d'Affaires Estimé (FCFA/Jour)",
            min_value=0, max_value=500000, value=15000, step=1000)

    # 2.3 Champ Libre (Optionnel)
    notes = st.text_area("📝 Notes Additionnelles")

    st.markdown("---")
    # --- Bouton de Soumission ---
    soumission = st.form_submit_button("✅ Enregistrer les Données")

# --- Logique de Soumission ---
if soumission:
    # Validation minimale
    if not nom_vendeur or not localisation:
        st.error("Veuillez remplir au moins le Nom du Vendeur et la Localisation.")
    else:
        # Création de l'enregistrement de données
        nouvelle_entree = {
            "Nom_Vendeur": nom_vendeur,
            "Localisation": localisation,
            "Type_Point_Vente": type_point_vente,
            "Experience_Annee": experience_vendeur,
            "Age_Vendeur": age_vendeur,
            "Prix_Vente_FCFA": prix_vente,
            "Clients_Par_Jour": clients_par_jour,
            "CA_Estime_FCFA": chiffre_affaires_estime,
            "Notes": notes,
        }

        # Ajout à la liste de la session
        st.session_state.donnees_cafe.append(nouvelle_entree)

        # Affichage d'un message de succès
        st.success(f"🎉 Données de **{nom_vendeur}** enregistrées avec succès !")
        
# --- Section d'Affichage des Données Collectées ---
st.sidebar.title("📊 Aperçu des Données Collectées")

if st.session_state.donnees_cafe:
    # Conversion de la liste en DataFrame pour un affichage structuré
    df = pd.DataFrame(st.session_state.donnees_cafe)
    
    st.sidebar.metric("Total d'Enregistrements", len(df))
    st.sidebar.dataframe(df.tail(20)) # Afficher les 10 dernières entrées dans la barre latérale

    st.header("Données Enregistrées (Tableau Récapitulatif)")
    st.dataframe(df)

    # Bouton de téléchargement (pour l'exportation des données)
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="⬇️ Télécharger les Données au format CSV",
        data=csv,
        file_name='donnees_cafe_touba_collecte.csv',
        mime='text/csv',
    )
else:
    st.sidebar.info("Aucune donnée n'a encore été soumise.")
    
st.markdown("""
<style>
    .st-emotion-cache-1c0f00f { /* Cible le style du form */
        border: 2px solid #008000;
        padding: 20px;
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)