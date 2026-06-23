import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="Bro Bot 🤙", page_icon="🤙", layout="centered")

# ---------------- Language setup ----------------
LANGUAGES = {
    "English": "en",
    "Hindi (हिंदी)": "hi",
    "Telugu (తెలుగు)": "te",
    "Spanish (Español)": "es",
    "French (Français)": "fr",
    "German (Deutsch)": "de",
    "Japanese (日本語)": "ja",
    "Arabic (العربية)": "ar",
}

UI_TEXT = {
    "en": {"title": "Bro Bot", "subtitle": "Active now",
           "placeholder": "Message...", "reset": "🔄 Reset chat",
           "lang_label": "Reply language",
           "key_missing": "Server isn't configured with an API key yet."},
    "hi": {"title": "ब्रो बॉट", "subtitle": "अभी सक्रिय",
           "placeholder": "मैसेज लिखो...", "reset": "🔄 चैट रीसेट करें",
           "lang_label": "जवाब की भाषा",
           "key_missing": "सर्वर पर अभी API key सेट नहीं है।"},
    "te": {"title": "బ్రో బాట్", "subtitle": "ఇప్పుడు యాక్టివ్",
           "placeholder": "మెసేజ్ టైప్ చేయి...", "reset": "🔄 చాట్ రీసెట్ చేయి",
           "lang_label": "రిప్లై భాష",
           "key_missing": "సర్వర్‌లో API key సెట్ చేయలేదు."},
    "es": {"title": "Bro Bot", "subtitle": "Activo ahora",
           "placeholder": "Mensaje...", "reset": "🔄 Reiniciar chat",
           "lang_label": "Idioma de respuesta",
           "key_missing": "El servidor no tiene una API key configurada."},
    "fr": {"title": "Bro Bot", "subtitle": "Actif maintenant",
           "placeholder": "Message...", "reset": "🔄 Réinitialiser",
           "lang_label": "Langue de réponse",
           "key_missing": "Le serveur n'a pas de clé API configurée."},
    "de": {"title": "Bro Bot", "subtitle": "Jetzt aktiv",
           "placeholder": "Nachricht...", "reset": "🔄 Chat zurücksetzen",
           "lang_label": "Antwortsprache",
           "key_missing": "Der Server hat keinen API-Schlüssel konfiguriert."},
    "ja": {"title": "ブロボット", "subtitle": "オンライン",
           "placeholder": "メッセージ...", "reset": "🔄 リセット",
           "lang_label": "返信言語",
           "key_missing": "サーバーにAPIキーが設定されていません。"},
    "ar": {"title": "برو بوت", "subtitle": "نشط الآن",
           "placeholder": "اكتب رسالة...", "reset": "🔄 إعادة ضبط",
           "lang_label": "لغة الرد",
           "key_missing": "لم يتم ضبط مفتاح API على الخادم."},
}

with st.sidebar:
    lang_name = st.selectbox("🌐 Reply language", list(LANGUAGES.keys()))
lang_code = LANGUAGES[lang_name]
T = UI_TEXT.get(lang_code, UI_TEXT["en"])

MODEL = "llama-3.3-70b-versatile"  # fixed, no longer user-facing
api_key = os.environ.get("GROQ_API_KEY")

# ---------------- Instagram-style CSS ----------------
st.markdown("""
<style>
header, #MainMenu, footer {visibility: hidden;}
.block-container {padding-top: 1rem; max-width: 480px;}

.ig-header {
    display: flex; align-items: center; gap: 12px;
    padding: 10px 4px 16px 4px;
    border-bottom: 1px solid #2b2b2b;
    margin-bottom: 10px;
}
.ig-avatar {
    width: 42px; height: 42px; border-radius: 50%;
    background: linear-gradient(45deg,#feda75,#fa7e1e,#d62976,#962fbf,#4f5bd5);
    display: flex; align-items: center; justify-content: center;
    font-size: 20px;
}
.ig-name { font-weight: 600; font-size: 16px; color: #fafafa; line-height: 1.1;}
.ig-status { font-size: 12px; color: #8e8e8e; }

.bubble-row { display: flex; margin: 4px 0; }
.bubble-row.user { justify-content: flex-end; }
.bubble-row.assistant { justify-content: flex-start; }

.bubble {
    max-width: 75%;
    padding: 10px 14px;
    border-radius: 20px;
    font-size: 15px;
    line-height: 1.35;
    word-wrap: break-word;
}
.bubble.user {
    background: linear-gradient(45deg,#4f5bd5,#962fbf,#d62976);
    color: white;
    border-bottom-right-radius: 6px;
}
.bubble.assistant {
    background: #262626;
    color: #fafafa;
    border-bottom-left-radius: 6px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown(f"""
<div class="ig-header">
    <div class="ig-avatar">🤙</div>
    <div>
        <div class="ig-name">{T['title']}</div>
        <div class="ig-status">{T['subtitle']}</div>
    </div>
</div>
""", unsafe_allow_html=True)

SYSTEM_PROMPT = f"""You are "Bro", the user's witty, slightly chaotic best friend.
Personality rules:
- Talk like a real friend texting, casual, warm, funny, a little sarcastic.
- Roast the user lightly and lovingly when it fits, but always have their back.
- Keep replies short-ish (2-5 sentences) unless asked for more.
- Use humor, emojis sparingly, and never sound like a corporate assistant.
- If the user is genuinely upset or in distress, drop the jokes and be real and supportive.
- ALWAYS reply in {lang_name}, regardless of what language the user writes in, unless they explicitly ask you to switch.
"""

if "lang_code" not in st.session_state or st.session_state.lang_code != lang_code:
    st.session_state.lang_code = lang_code
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
else:
    st.session_state.messages[0] = {"role": "system", "content": SYSTEM_PROMPT}

# ---------------- Render bubbles ----------------
for msg in st.session_state.messages[1:]:
    role = msg["role"]
    st.markdown(f"""
    <div class="bubble-row {role}">
        <div class="bubble {role}">{msg['content']}</div>
    </div>
    """, unsafe_allow_html=True)

if prompt := st.chat_input(T["placeholder"]):
    if not api_key:
        st.error(T["key_missing"])
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})
    st.markdown(f"""
    <div class="bubble-row user">
        <div class="bubble user">{prompt}</div>
    </div>
    """, unsafe_allow_html=True)

    client = Groq(api_key=api_key)
    placeholder = st.empty()
    full_reply = ""
    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=st.session_state.messages,
            temperature=0.9,
            max_tokens=512,
            stream=True,
        )
        for chunk in stream:
            delta = chunk.choices[0].delta.content or ""
            full_reply += delta
            placeholder.markdown(f"""
            <div class="bubble-row assistant">
                <div class="bubble assistant">{full_reply}▌</div>
            </div>
            """, unsafe_allow_html=True)
        placeholder.markdown(f"""
        <div class="bubble-row assistant">
            <div class="bubble assistant">{full_reply}</div>
        </div>
        """, unsafe_allow_html=True)
    except Exception as e:
        full_reply = f"Bro's wifi died 💀 ({e})"
        placeholder.markdown(f"""
        <div class="bubble-row assistant">
            <div class="bubble assistant">{full_reply}</div>
        </div>
        """, unsafe_allow_html=True)

    st.session_state.messages.append({"role": "assistant", "content": full_reply})

with st.sidebar:
    if st.button(T["reset"]):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()