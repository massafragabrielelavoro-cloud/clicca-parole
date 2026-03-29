import streamlit as st
import random

# 1. Il nostro dizionario "Architettonico" (Le 50 coppie)
vocab_db = {
    "Good": ["beneficial", "advantageous", "favorable"],
    "Bad": ["detrimental", "adverse", "harmful"],
    "Big": ["substantial", "significant", "considerable"],
    "Small": ["marginal", "negligible", "minor"],
    "Many": ["numerous", "a multitude of", "countless"],
    "Important": ["crucial", "paramount", "pivotal"],
    "Think": ["maintain", "assert", "advocate"],
    "Show": ["illustrate", "reveal", "demonstrate"],
    "Change": ["modify", "alter", "transform"],
    "Use": ["utilize", "employ", "harness"],
    "Make": ["produce", "generate", "formulate"],
    "Find": ["discover", "ascertain", "identify"],
    "Problem": ["issue", "dilemma", "obstacle"],
    "Result": ["outcome", "consequence", "repercussion"],
    "Idea": ["concept", "notion", "perspective"],
    "Help": ["assist", "facilitate", "support"],
    "People": ["individuals", "citizens", "the public"],
    "Cause": ["trigger", "engender", "induce"],
    "Fast": ["rapid", "swift", "accelerated"],
    "Slow": ["sluggish", "gradual", "prolonged"],
    "Hard": ["demanding", "arduous", "formidable"],
    "Easy": ["effortless", "straightforward", "uncomplicated"],
    "Grow": ["expand", "flourish", "proliferate"],
    "Shrink": ["diminish", "decline", "plummet"],
    "Start": ["initiate", "commence", "incept"],
    "Stop": ["cease", "halt", "terminate"],
    "Say": ["state", "articulate", "express"],
    "Look": ["observe", "perceive", "scrutinize"],
    "Agree": ["concur", "consent", "acknowledge"],
    "Disagree": ["dissent", "dispute", "contradict"],
    "Rich": ["affluent", "wealthy", "prosperous"],
    "Poor": ["impoverished", "destitute", "disadvantaged"],
    "Happy": ["content", "euphoric", "elated"],
    "Sad": ["despondent", "melancholic", "miserable"],
    "Always": ["consistently", "perpetually", "invariably"],
    "Never": ["seldom", "rarely", "at no time"],
    "Safe": ["secure", "protected", "invulnerable"],
    "Dangerous": ["perilous", "hazardous", "precarious"],
    "New": ["innovative", "novel", "contemporary"],
    "Old": ["obsolete", "antiquated", "outdated"],
    "Right": ["accurate", "precise", "flawless"],
    "Wrong": ["erroneous", "fallacious", "flawed"],
    "Improve": ["enhance", "ameliorate", "elevate"],
    "Worsen": ["exacerbate", "deteriorate", "aggravate"],
    "Prevent": ["deter", "thwart", "hinder"],
    "Need": ["require", "demand", "necessitate"],
    "Want": ["desire", "crave", "aspire to"],
    "Same": ["identical", "equivalent", "indistinguishable"],
    "Different": ["distinct", "diverse", "disparate"],
    "Buy": ["purchase", "acquire", "procure"]
}

# 2. Inizializzazione dello stato del gioco
if 'score' not in st.session_state:
    st.session_state.score = 0
if 'current_word' not in st.session_state:
    st.session_state.current_word = random.choice(list(vocab_db.keys()))

st.title("🎯 IELTS Band 8.0 - Speed Matcher")
st.write(f"**Punteggio attuale:** {st.session_state.score}")
st.markdown("---")

# 3. Logica del round
target_category = st.session_state.current_word
correct_answers = vocab_db[target_category]
correct_choice = random.choice(correct_answers)

# Peschiamo 3 risposte sbagliate a caso da altre categorie
wrong_choices = []
all_other_categories = [k for k in vocab_db.keys() if k != target_category]
random_wrong_categories = random.sample(all_other_categories, 3)
for cat in random_wrong_categories:
    wrong_choices.append(random.choice(vocab_db[cat]))

# Mischiamo i pulsanti
options = [correct_choice] + wrong_choices
random.shuffle(options)

# 4. Interfaccia utente
st.subheader(f"Trova il sinonimo accademico per: **{target_category.upper()}**")

# Creiamo i bottoni per le risposte
col1, col2 = st.columns(2)
for i, option in enumerate(options):
    with col1 if i % 2 == 0 else col2:
        if st.button(option, use_container_width=True):
            if option == correct_choice:
                st.success("✅ Esatto! Ottimo lavoro.")
                st.session_state.score += 1
            else:
                st.error(f"❌ Sbagliato. La risposta giusta era: {correct_choice}")
                st.session_state.score = 0 # Azzera il punteggio se sbagli
            
            # Prepara la prossima parola
            st.session_state.current_word = random.choice(list(vocab_db.keys()))
            st.rerun()
