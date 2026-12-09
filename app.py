import base64
import html
import random
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
AUDIO_DIR = BASE_DIR / "audio"

st.set_page_config(
    page_title="Happy Birthday, Kavya! ♡",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------- Theme and styling -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500;1,600&display=swap');
:root {
  --pink:#ff4f9a; --hot:#f51d83; --rose:#db397e; --pale:#fff0f7;
  --ink:#71324f; --muted:#95677f;
}
html { scroll-behavior:smooth; }
.stApp {
  background:
    radial-gradient(circle at 12% 18%,rgba(255,255,255,.85),transparent 27%),
    radial-gradient(circle at 88% 72%,rgba(255,255,255,.72),transparent 28%),
    linear-gradient(135deg,#fff3f8 0%,#ffe1ef 48%,#f1e7ff 100%);
  color:var(--ink);
  font-family:'DM Sans',sans-serif;
}
header[data-testid="stHeader"] { background:rgba(255,240,247,.45); }
.block-container { max-width:1120px; padding-top:5.2rem; padding-bottom:3rem; }
section[data-testid="stSidebar"] { display:none; }
div[data-testid="stToolbar"] { visibility:hidden; }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:#873d63; }
p,li { color:#81566e; }
a { color:#d73580 !important; }
.birthday-entry-link { color:white !important; }
div.stButton > button {
  border:1px solid rgba(255,255,255,.9);
  border-radius:999px;
  padding:.72rem 1.35rem;
  color:white;
  background:linear-gradient(110deg,#f43c8c,#d92b7d);
  box-shadow:0 10px 24px rgba(226,48,126,.20);
  font-weight:700;
  transition:transform .2s ease, box-shadow .2s ease;
}
div.stButton > button:hover { transform:translateY(-2px); box-shadow:0 14px 28px rgba(226,48,126,.28); color:white; border-color:white; }
div.stButton > button:focus { box-shadow:0 0 0 .2rem rgba(244,60,140,.2); }
div[data-testid="stImage"] img { border-radius:12px; }
.birthday-card-image {
  display:block; width:min(100%,760px); max-height:480px; height:auto;
  object-fit:contain; margin:24px auto; border-radius:18px;
  box-shadow:0 12px 30px rgba(133,56,93,.14);
}
.glass-card {
  background:rgba(255,255,255,.57);
  border:1px solid rgba(255,255,255,.84);
  box-shadow:0 24px 70px rgba(180,62,120,.14);
  backdrop-filter:blur(20px);
  -webkit-backdrop-filter:blur(20px);
  border-radius:30px;
  padding:clamp(22px,4vw,48px);
}
.eyebrow { color:#d94a8c; font:700 10px 'DM Sans',sans-serif; letter-spacing:2.5px; text-align:center; }
.script { font:italic 21px 'Playfair Display',serif; color:#98627e; text-align:center; }
.hero-title { font:600 clamp(65px,10vw,112px)/1 'Playfair Display',serif; color:#dc3984; letter-spacing:-4px; text-align:center; margin:.1em 0; }
.hero-copy { text-align:center; max-width:610px; margin:1rem auto 1.7rem; line-height:1.9; color:#89627a; }
.center { text-align:center; }
.section-gap { height:5rem; }
.chapter-title { text-align:center; font:600 clamp(42px,6vw,66px)/1.1 'Playfair Display',serif; color:#873d63; margin:.25em 0; }
.chapter-title em { color:#e43c89; font-weight:500; }
.subcopy { text-align:center; color:#986d84; line-height:1.8; margin:0 auto 2rem; max-width:650px; }
.navbar {
 position:fixed; z-index:999; top:10px; left:50%; transform:translateX(-50%);
 width:min(1080px,calc(100% - 28px)); display:flex; align-items:center; justify-content:space-between;
 padding:12px 20px; border-radius:20px; background:rgba(255,255,255,.72);
 border:1px solid rgba(255,255,255,.9); box-shadow:0 10px 35px rgba(180,62,120,.12);
 backdrop-filter:blur(20px); -webkit-backdrop-filter:blur(20px);
}
.nav-brand { font:600 23px 'Playfair Display',serif; color:#bd286d; white-space:nowrap; }
.nav-items { display:flex; gap:clamp(10px,2.5vw,27px); flex-wrap:wrap; justify-content:center; }
.nav-items a { font:500 12px 'DM Sans',sans-serif; text-decoration:none; color:#87536d !important; }
.nav-items a:hover { color:#e52b82 !important; }
.nav-note { color:#c52b70; font-size:12px; white-space:nowrap; }
.photo-frame {
 background:#fff; padding:12px 12px 18px; border-radius:8px;
 box-shadow:0 12px 28px rgba(133,56,93,.15); transform:rotate(-1deg);
 max-width:390px; margin:0 auto;
}
.photo-caption { font:italic 14px 'Playfair Display',serif; color:#9b6680; text-align:center; padding-top:12px; }
.message-card { background:rgba(255,255,255,.5); border:1px solid rgba(255,255,255,.8); border-radius:22px; padding:22px; line-height:1.9; }
.letter-tile {
 background:rgba(255,255,255,.58); border:1px solid rgba(255,255,255,.88);
 border-radius:26px; padding:28px 20px; text-align:center; min-height:220px;
 box-shadow:0 15px 40px rgba(180,62,120,.10);
}
.envelope-icon { font-size:62px; line-height:1.3; }
.letter-name { font:600 23px 'Playfair Display',serif; color:#a33d70; }
.small-muted { color:#9b7188; font-size:12px; }
div[data-testid="stAudio"] { border-radius:16px; }
footer { text-align:center; color:#a27b91; font-size:11px; padding:25px 0 5px; }
@media(max-width:720px) {
 .navbar { padding:10px 12px; top:7px; }
 .nav-brand { font-size:18px; }
 .nav-items { gap:8px 12px; }
 .nav-items a { font-size:10px; }
 .nav-note { display:none; }
 .block-container { padding-top:5.5rem; }
 .section-gap { height:3rem; }
}
</style>
""", unsafe_allow_html=True)

# Sticky navigation with in-page anchors.
st.markdown("""
<div class="navbar">
  <div class="nav-brand">Kavya ♡</div>
  <div class="nav-items">
    <a href="#welcome">Welcome</a>
    <a href="#birthday">Birthday</a>
    <a href="#cake">Cake</a>
    <a href="#letters">Letters</a>
    <a href="#ending">Final wish</a>
  </div>
  <div class="nav-note">♫ Birthday edition</div>
</div>
""", unsafe_allow_html=True)

# State survives Streamlit reruns.
if "cake_cut" not in st.session_state:
    st.session_state.cake_cut = False
if "opened_letter" not in st.session_state:
    st.session_state.opened_letter = None
if "active_audio" not in st.session_state:
    st.session_state.active_audio = None

# ----------------------------- Chapter 1 -------------------------------------
st.markdown('<div id="welcome"></div><div class="section-gap"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="glass-card">
  <div class="eyebrow">✦ &nbsp; A LITTLE BIRTHDAY SURPRISE &nbsp; ✦</div>
  <p class="script">A little world, created just to celebrate</p>
  <div class="hero-title">Kavya<span style="color:#ff9ac4">.</span></div>
  <p class="hero-copy">Today is all about you — your dreams, your smile, and all the beautiful things still waiting for you.</p>
  <div class="center"><a class="birthday-entry-link" href="#birthday" style="display:inline-block;background:linear-gradient(110deg,#f43c8c,#d92b7d);padding:14px 25px;border-radius:30px;text-decoration:none;font-weight:700;">Enter your birthday world&nbsp; →</a></div>
  <p class="center small-muted" style="margin-top:28px;letter-spacing:1px">Made with warm wishes ♡</p>
</div>
""", unsafe_allow_html=True)

# ----------------------------- Chapter 2 -------------------------------------
birthday_image = base64.b64encode((ASSETS_DIR / "birthday-kavya.webp").read_bytes()).decode("ascii")
st.markdown('<div class="section-gap"></div><div id="birthday"></div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="eyebrow">CHAPTER 02 · YOUR SPECIAL DAY</div>
<div class="chapter-title">Happy Birthday,<br><em>Kavya!</em></div>
<p class="subcopy">Another year, another beautiful chapter of your life.</p>
<div class="glass-card center">
  <div style="font-size:28px;color:#f8a04c;letter-spacing:15px">♢ ♢ ♢</div>
  <img class="birthday-card-image" src="data:image/webp;base64,{birthday_image}" alt="Birthday cake with Happy Birthday Kavya written on it">
  <div style="font-size:92px;line-height:1.2">🎂</div>
  <p style="font:italic 20px 'Playfair Display',serif;color:#875b75;max-width:560px;margin:20px auto">
    May this year bring you happiness, confidence, beautiful opportunities and countless reasons to smile.
  </p>
  <div class="eyebrow">MAKE THIS YEAR BEAUTIFUL ✨</div>
</div>
""", unsafe_allow_html=True)

# ----------------------------- Chapter 3 -------------------------------------
st.markdown('<div class="section-gap"></div><div id="cake"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="eyebrow">CHAPTER 03 · A LITTLE CELEBRATION</div>
<div class="chapter-title">Make a wish.<br><em>Cut the cake!</em></div>
<p class="subcopy">Ready for your little birthday moment?</p>
""", unsafe_allow_html=True)

cake_col1, cake_col2, cake_col3 = st.columns([1, 2, 1])
with cake_col2:
    if st.session_state.cake_cut:
        st.markdown("""
        <h3 style="color:#d73580">Happy Birthday, Kavya!</h3>
        <p style="color:#81566e">Your cake has been cut! Sending ten seconds of birthday magic. 🌹🍫</p>
        """, unsafe_allow_html=True)
        # Cake slice moves away while roses, chocolates and confetti fall for ten seconds.
        components.html("""
        <div class="scene">
          <div class="cake">
            <div class="candles"><i></i><i></i><i></i></div>
            <div class="top">♡　●　♡</div>
            <div class="body"><span>✦　♡　✦</span></div>
            <div class="base"></div>
            <div class="slice"><b></b></div>
            <div class="plate"></div>
          </div>
          <div class="rain" id="rain"></div>
        </div>
        <style>
          .scene{height:270px;position:relative;overflow:hidden;border-radius:20px;background:linear-gradient(145deg,#fff4f9,#f9eaff)}
          .cake{position:absolute;width:270px;height:220px;left:50%;top:8px;transform:translateX(-50%)}
          .plate{position:absolute;bottom:13px;left:0;width:270px;height:22px;border-radius:50%;background:#fff;box-shadow:0 5px 12px #e9b4ce}
          .base{position:absolute;bottom:31px;left:22px;width:226px;height:30px;border-radius:0 0 25px 25px;background:#ed78aa}
          .body{position:absolute;bottom:57px;left:30px;width:210px;height:90px;border:3px solid #fff5f9;border-radius:12px 12px 18px 18px;background:repeating-linear-gradient(0deg,#f69fc2 0 25px,#fff0f6 25px 35px);display:flex;align-items:center;justify-content:center;color:#fff;font-size:16px}
          .top{position:absolute;z-index:2;bottom:143px;left:30px;width:210px;height:42px;border-radius:50%;border:3px solid white;background:linear-gradient(#fff8fb,#ffb5d3);display:grid;place-items:center;color:#df4489;font-size:18px}
          .candles{position:absolute;z-index:3;bottom:177px;left:0;right:0;display:flex;justify-content:center;gap:25px}
          .candles i{width:9px;height:37px;border-radius:4px;background:repeating-linear-gradient(135deg,#fff 0 5px,#ed6ca4 5px 9px);position:relative}
          .candles i:before{content:"";position:absolute;top:-12px;left:1px;width:8px;height:12px;border-radius:80% 0 80% 80%;background:#ffb43e;transform:rotate(45deg);box-shadow:0 0 12px #ffb43e}
          .slice{position:absolute;z-index:5;bottom:60px;right:30px;width:62px;height:77px;opacity:0;transform:translate(0,0) rotate(0);background:linear-gradient(0deg,#f69fc2 0 28%,#fff0f6 28% 43%,#f69fc2 43% 72%,#fff0f6 72%);clip-path:polygon(0 0,100% 0,85% 100%,15% 100%);animation:takeSlice 1.5s .2s ease-out forwards}
          .slice b{display:block;height:13px;background:#fff6fa;border-radius:50%}
          @keyframes takeSlice{0%{opacity:0;transform:translate(0,0) rotate(0)}20%{opacity:1}100%{opacity:1;transform:translate(76px,-10px) rotate(12deg)}}
          .rain{position:absolute;inset:0;pointer-events:none}
          .drop{position:absolute;top:-35px;animation:fall var(--dur) linear var(--delay) forwards;font-size:var(--size)}
          @keyframes fall{to{transform:translate(var(--drift),310px) rotate(540deg);opacity:.08}}
        </style>
        <script>
          const box=document.getElementById('rain');
          const symbols=['🌹','🍫','🌸','💗','✨','🍬','🌷','🎉'];
          for(let i=0;i<100;i++){
            const e=document.createElement('span');e.className='drop';
            e.textContent=symbols[Math.floor(Math.random()*symbols.length)];
            e.style.left=Math.random()*100+'%';
            e.style.setProperty('--dur',(2.8+Math.random()*4)+'s');
            e.style.setProperty('--delay',(Math.random()*1.5)+'s');
            e.style.setProperty('--size',(17+Math.random()*15)+'px');
            e.style.setProperty('--drift',(Math.random()*100-50)+'px');
            box.appendChild(e);
          }
          setTimeout(()=>{box.innerHTML='';},10000);
        </script>
        """, height=280, scrolling=False)
        st.success("Cake-cutting celebration started!")
        birthday_path = AUDIO_DIR / "birthday-song.mp3"
        if birthday_path.exists() and st.session_state.active_audio == "cake":
            st.audio(birthday_path.read_bytes(), format="audio/mp3", autoplay=True)
        if st.button("Celebrate again (reset cake)", key="reset_cake"):
            st.session_state.cake_cut = False
            st.rerun()
    else:
        st.markdown("""
        <div style="height:205px;position:relative;max-width:300px;margin:0 auto">
          <div style="position:absolute;bottom:18px;left:5%;width:90%;height:20px;border-radius:50%;background:#fff;box-shadow:0 5px 12px #e9b4ce"></div>
          <div style="position:absolute;bottom:35px;left:14%;width:72%;height:34px;border-radius:0 0 24px 24px;background:#ed78aa"></div>
          <div style="position:absolute;bottom:62px;left:17%;width:66%;height:90px;border:3px solid #fff5f9;border-radius:12px 12px 18px 18px;background:repeating-linear-gradient(0deg,#f69fc2 0 25px,#fff0f6 25px 35px);display:grid;place-items:center;color:white;font-size:20px">✦　♡　✦</div>
          <div style="position:absolute;bottom:137px;left:17%;width:66%;height:42px;border-radius:50%;border:3px solid white;background:linear-gradient(#fff8fb,#ffb5d3);display:grid;place-items:center;color:#df4489;font-size:18px">♡　●　♡</div>
          <div style="position:absolute;bottom:176px;left:35%;right:35%;display:flex;justify-content:space-between"><span style="height:34px;width:8px;background:repeating-linear-gradient(135deg,#fff 0 5px,#ed6ca4 5px 9px);border-radius:4px"></span><span style="height:40px;width:8px;background:repeating-linear-gradient(135deg,#fff 0 5px,#ed6ca4 5px 9px);border-radius:4px"></span><span style="height:34px;width:8px;background:repeating-linear-gradient(135deg,#fff 0 5px,#ed6ca4 5px 9px);border-radius:4px"></span></div>
        </div>
        <p style="font:italic 19px 'Playfair Display',serif;color:#80536c">Close your eyes, make a wish, and tap the button.</p>
        """, unsafe_allow_html=True)
        if st.button("🔪  CUT THE CAKE!  ♡", key="cut_cake", use_container_width=True):
            st.session_state.cake_cut = True
            st.session_state.opened_letter = None
            st.session_state.active_audio = "cake"
            st.rerun()
        st.caption("Your celebration begins when you press the button.")

# ----------------------------- Chapter 4 -------------------------------------
st.markdown('<div class="section-gap"></div><div id="letters"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="eyebrow">CHAPTER 04 · TWO LITTLE LETTERS</div>
<div class="chapter-title">Open a little<br><em>birthday note.</em></div>
<p class="subcopy">Two photographs, two wishes, and a little encouragement for the road ahead.</p>
""", unsafe_allow_html=True)

letters = [
    {
        "title": "A beautiful smile",
        "subtitle": "A little note for you",
        "photo": ASSETS_DIR / "kavya-photo-1.webp",
        "caption": "A moment to remember ♡",
        "message": [
            "Some people have a way of making ordinary moments look beautiful.",
            "May you always carry that confidence, strength and beautiful smile wherever life takes you.",
            "Never stop believing in yourself. There are so many wonderful things waiting for you."
        ],
    },
    {
        "title": "A little happiness",
        "subtitle": "A wish for your future",
        "photo": ASSETS_DIR / "kavya-photo-2.webp",
        "caption": "Keep finding reasons to smile ♡",
        "message": [
            "Life is full of new beginnings, unexpected opportunities and beautiful surprises.",
            "I hope you achieve everything you've been working towards. May your dreams become your achievements and may your journey be filled with happiness.",
            "Keep smiling, keep growing and always be proud of yourself."
        ],
    },
]

left, right = st.columns(2, gap="large")
for idx, (col, letter) in enumerate(zip([left, right], letters)):
    with col:
        st.markdown(f"""
        <div class="letter-tile">
          <div class="envelope-icon">💌</div>
          <div class="letter-name">{html.escape(letter['title'])}</div>
          <div class="small-muted">{html.escape(letter['subtitle'])}</div>
          <div class="eyebrow" style="margin-top:18px">LETTER 0{idx+1}</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button(f"Open letter {idx+1} ↗", key=f"open_letter_{idx}", use_container_width=True):
            st.session_state.opened_letter = idx
            st.session_state.active_audio = "letter"
            st.rerun()

if st.session_state.opened_letter is not None:
    letter = letters[st.session_state.opened_letter]
    st.markdown('<div class="section-gap"></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="eyebrow">A LITTLE NOTE FOR YOU · LETTER 0{st.session_state.opened_letter+1}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="chapter-title" style="font-size:42px">{html.escape(letter["title"])}</div>', unsafe_allow_html=True)
    photo_col, message_col = st.columns([1, 1.15], gap="large")
    with photo_col:
        if letter["photo"].exists():
            st.image(str(letter["photo"]), use_container_width=True)
            st.markdown(f'<div class="photo-caption">{html.escape(letter["caption"])}</div>', unsafe_allow_html=True)
        else:
            st.error("The photograph is missing. Check the assets folder.")
    with message_col:
        st.markdown('<div class="message-card">', unsafe_allow_html=True)
        for paragraph in letter["message"]:
            st.markdown(paragraph)
        st.markdown('<p style="font:italic 15px Playfair Display,serif;color:#9b6b83;margin-top:20px">With warm wishes,<br><strong style="font-size:24px;color:#d73a80">EX ♡</strong></p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        piano_path = AUDIO_DIR / "soft-piano.mp3"
        if piano_path.exists() and st.session_state.active_audio == "letter":
            st.markdown("**A little music for this letter**")
            st.audio(piano_path.read_bytes(), format="audio/mp3", autoplay=True)
        if st.button("← Back to both letters", key="back_letters"):
            st.session_state.opened_letter = None
            st.session_state.active_audio = None
            st.rerun()

st.markdown('<p class="center small-muted" style="margin-top:24px">Tap either letter to open its photograph and message. ♡</p>', unsafe_allow_html=True)

# ----------------------------- Chapter 5 -------------------------------------
st.markdown('<div class="section-gap"></div><div id="ending"></div>', unsafe_allow_html=True)
st.markdown("""
<div class="glass-card center">
  <div class="eyebrow">CHAPTER 05 · ONE LAST WISH</div>
  <div class="chapter-title">A wish that<br><em>goes with you...</em></div>
  <div style="max-width:650px;margin:30px auto;text-align:left;line-height:1.95;color:#81566e">
    <p>Dear Kavya,</p>
    <p>Life takes everyone on different paths, and every person has their own journey to follow.</p>
    <p>Today, I just wanted to take a moment to wish you a future filled with happiness, success, courage and beautiful opportunities.</p>
    <p>May you achieve the dreams you hold close to your heart. May you find reasons to smile even on difficult days, and may life surprise you with wonderful things.</p>
    <p>No expectations, no conditions — just genuine good wishes for your happiness.</p>
    <p style="font:italic 20px 'Playfair Display',serif;color:#d73980">Keep shining. Your best chapters are still waiting to be written. ✨</p>
  </div>
  <p style="font:italic 16px 'Playfair Display',serif;color:#98647f">With warm wishes,</p>
  <div style="font:600 38px 'Playfair Display',serif;color:#d73580">EX <span style="color:#f17cac">♡</span></div>
  <hr style="border:0;border-top:1px solid #e9a2c3;margin:28px 0">
  <h2 style="color:#d73580">Happy Birthday, Kavya!</h2>
  <p class="small-muted">May life always give you reasons to smile.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="center" style="margin-top:25px">', unsafe_allow_html=True)
if st.button("↻  Replay your birthday journey", key="replay"):
    st.session_state.cake_cut = False
    st.session_state.opened_letter = None
    st.session_state.active_audio = None
    st.rerun()
st.markdown('</div>', unsafe_allow_html=True)
st.markdown('<footer>Created with kindness, just for your special day. ♡</footer>', unsafe_allow_html=True)
