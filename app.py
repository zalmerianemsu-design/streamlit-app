import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np

st.set_page_config(page_title="Zedric D. Almeria", page_icon="👤", layout="wide")

# ---------------- Sidebar navigation ----------------
PAGES = {
    "Profile": "👤",
    "Calculator": "🧮",
    "Cup Game": "🎮",
}

if "page" not in st.session_state:
    st.session_state.page = "Profile"


def go(name):
    st.session_state.page = name


with st.sidebar:
    st.markdown("## ZEDRIC D. ALMERIA")
    st.caption("BSME2B · NEMSU")
    st.divider()
    for name, icon in PAGES.items():
        st.button(
            f"{icon}  {name}",
            key=f"nav_{name}",
            on_click=go,
            args=(name,),
            use_container_width=True,
            type="primary" if st.session_state.page == name else "secondary",
        )

page = st.session_state.page


# ---------------- Page: Profile ----------------
def profile_page():
    st.header("ZEDRIC D. ALMERIA")
    st.title("My First Streamlit App")
    st.write("Built following the DataCamp Streamlit tutorial.")

    st.subheader("About Me")
    col1, col2 = st.columns([1, 2], gap="large")

    with col1:
        st.image("photo1.jpg", caption="Zedric D. Almeria", width=250)

    with col2:
        st.write("**Full name:** Zedric D. Almeria")
        st.write("**Course / Section:** BSME2B")
        st.write("**School:** North Eastern Mindanao State University")
        st.write("**Hobbies:** gaming, music, poems")
        st.write("**Goal:** My dream and goal is to finish my studies and fulfill my mom's dream of going to Disneyland.")

    st.subheader("My Weekly Study Hours")
    my_data = pd.DataFrame({
        "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
        "Hours": [2, 3, 1, 4, 2, 5, 3],
    })
    st.dataframe(my_data)
    st.bar_chart(my_data.set_index("Day"))

    df = pd.DataFrame(np.random.randn(20, 3), columns=["A", "B", "C"])
    st.subheader("Sample Data Table")
    st.dataframe(df)

    st.subheader("Line Chart")
    st.line_chart(df)


# ---------------- Page: Calculator ----------------
def calculator_page():
    st.subheader("ZEDRIC'S CALCULATOR")

    num1 = st.number_input("First Number")
    num2 = st.number_input("Second Number")

    operation = st.selectbox("Operation", ["Multiply", "Divide", "Add", "Subtraction"])

    if st.button("Calculate"):
        if operation == "Multiply":
            result = num1 * num2
        elif operation == "Divide":
            result = num1 / num2 if num2 != 0 else None
        elif operation == "Add":
            result = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2

        if result is None:
            st.error("You can't divide by zero.")
        else:
            st.write("HERE'S THE RESULT:", result)


# ---------------- Page: Cup Game ----------------
GAME_HTML = """
<style>
  #game{background:#1e1e2e;color:#fff;font-family:sans-serif;border-radius:14px;
        padding:16px;text-align:center;max-width:100%;margin:auto}
  #msg{font-size:18px;height:28px;margin-bottom:6px}
  #board{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-bottom:10px}
  .chip{background:#2d2d44;border-radius:10px;padding:6px 12px;min-width:80px}
  .chip b{display:block;font-size:20px}
  .chip span{font-size:12px;opacity:.75}
  #bar{width:100%;max-width:420px;height:10px;background:#2d2d44;border-radius:6px;margin:0 auto 4px}
  #fill{height:100%;width:0;background:#f1c40f;border-radius:6px;transition:width .4s}
  #barlabel{font-size:12px;opacity:.8;margin-bottom:8px}
  #stage{position:relative;height:300px;margin:auto}
  .floor{position:absolute;left:0;right:0;top:288px;height:6px;background:#444;border-radius:3px}
  .wrap{position:absolute;top:170px;width:76px;height:120px;cursor:pointer;
        transition:left .35s ease-in-out}
  .cup{position:absolute;top:0;left:0;width:76px;height:120px;z-index:2;
       background:linear-gradient(90deg,#b03a2e,#e74c3c 50%,#b03a2e);
       clip-path:polygon(15% 0,85% 0,100% 100%,0 100%);
       transition:transform .5s ease}
  .wrap.lift .cup{transform:translateY(-110px)}
  .ball{position:absolute;bottom:4px;left:20px;width:36px;height:36px;border-radius:50%;
        background:radial-gradient(circle at 30% 30%,#fff,#f1c40f 60%,#d4a017);
        z-index:1;opacity:0;
        transition:transform .6s cubic-bezier(.3,1.6,.5,1),opacity .2s}
  .ball.show{opacity:1}
  .ball.air{transform:translateY(-150px)}
  .tag{position:absolute;top:126px;left:0;width:76px;font-size:12px;opacity:0}
  .wrap.chosen .tag{opacity:1}
  button{margin-top:10px;padding:10px 26px;font-size:16px;border:none;border-radius:8px;
         background:#ff4b4b;color:#fff;cursor:pointer}
  button:disabled{opacity:.5;cursor:not-allowed}
</style>

<div id="game">
  <div id="msg">Press Start!</div>

  <div id="board">
    <div class="chip"><b id="sStreak">0</b><span>Streak</span></div>
    <div class="chip"><b id="sBest">0</b><span>Best streak</span></div>
    <div class="chip"><b id="sCups">3</b><span>Cups</span></div>
  </div>
  <div id="bar"><div id="fill"></div></div>
  <div id="barlabel">0 / 7 wins to the next cup</div>

  <div id="stage"><div class="floor"></div></div>
  <button id="btn">Start</button>
</div>

<script>
  const SLOT = 92, MAXN = 7, PER = 7, START_N = 3;
  const stage = document.getElementById('stage');
  const btn = document.getElementById('btn');
  const msgEl = document.getElementById('msg');
  const sleep = ms => new Promise(r => setTimeout(r, ms));

  let N = START_N, streak = 0, best = 0;
  let ballCup = 0, phase = 'idle', order = [], wraps = [];

  try { best = parseInt(localStorage.getItem('bestStreak') || '0') || 0; } catch (e) {}

  function updateBoard() {
    document.getElementById('sStreak').textContent = streak;
    document.getElementById('sBest').textContent = best;
    document.getElementById('sCups').textContent = N;
    const into = streak % PER;
    document.getElementById('fill').style.width = (N >= MAXN ? 100 : (into / PER) * 100) + '%';
    document.getElementById('barlabel').textContent = N >= MAXN
      ? 'Max cups reached!'
      : into + ' / ' + PER + ' wins to the next cup';
  }

  function build(n) {
    stage.querySelectorAll('.wrap').forEach(el => el.remove());
    wraps = [];
    order = [];
    stage.style.width = (n * SLOT) + 'px';
    for (let i = 0; i < n; i++) {
      const w = document.createElement('div');
      w.className = 'wrap lift';
      w.innerHTML = '<div class="ball"></div><div class="cup"></div><div class="tag">👆 Your pick</div>';
      w.addEventListener('click', () => pick(i));
      stage.appendChild(w);
      wraps.push(w);
      order.push(i);
    }
    place();
  }

  function place() {
    order.forEach((cupId, slot) => {
      wraps[cupId].style.left = (slot * SLOT + 8) + 'px';
    });
  }

  async function start() {
    if (phase === 'busy' || phase === 'pick') return;
    phase = 'busy';
    btn.disabled = true;

    build(N);
    updateBoard();
    ballCup = Math.floor(Math.random() * N);
    msgEl.textContent = 'Watch the ball...';
    await sleep(700);

    const ball = wraps[ballCup].querySelector('.ball');
    ball.className = 'ball air show';
    ball.offsetWidth;
    ball.className = 'ball show';
    await sleep(1000);

    wraps.forEach(w => w.classList.remove('lift'));
    await sleep(800);

    msgEl.textContent = 'Shuffling...';
    const swaps = 8 + (N - START_N) * 2;
    for (let s = 0; s < swaps; s++) {
      let a = Math.floor(Math.random() * N);
      let b = Math.floor(Math.random() * N);
      while (b === a) b = Math.floor(Math.random() * N);
      [order[a], order[b]] = [order[b], order[a]];
      place();
      await sleep(430);
    }

    phase = 'pick';
    msgEl.textContent = 'Where is the ball? Click a cup!';
  }

  function pick(i) {
    if (phase !== 'pick') return;
    phase = 'done';
    wraps[i].classList.add('chosen');
    wraps.forEach(w => w.classList.add('lift'));

    if (i === ballCup) {
      streak++;
      if (streak > best) {
        best = streak;
        try { localStorage.setItem('bestStreak', String(best)); } catch (e) {}
      }
      if (streak % PER === 0 && N < MAXN) {
        N++;
        msgEl.textContent = '🎉 ' + streak + ' in a row! A cup was added (' + N + ' cups now)!';
      } else {
        msgEl.textContent = '🎉 You found the ball! Streak: ' + streak;
      }
      btn.textContent = 'Next round';
    } else {
      msgEl.textContent = '❌ Wrong cup! Streak ended at ' + streak + '. Back to ' + START_N + ' cups.';
      streak = 0;
      N = START_N;
      btn.textContent = 'Try again';
    }
    updateBoard();
    btn.disabled = false;
  }

  btn.addEventListener('click', start);
  build(N);
  updateBoard();
</script>
"""


def game_page():
    st.subheader("Find the Ball Game")
    st.write(
        "Press **Start**. Watch the ball drop under a cup, then follow it as the cups shuffle! "
        "Every **7 wins in a row** adds a cup. One mistake ends your streak."
    )
    components.html(GAME_HTML, height=620)


# ---------------- Show the selected page ----------------
if page == "Profile":
    profile_page()
elif page == "Calculator":
    calculator_page()
else:
    game_page()