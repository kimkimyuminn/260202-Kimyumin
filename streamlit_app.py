import math
import random
from fractions import Fraction
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="분수 탐험대 - 피자 왕국을 구하라!",
    page_icon="🍕",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #fff8e9 0%, #fffdf8 48%, #fff6ed 100%);
    }
    h1, h2, h3 { color: #713b24; }
    div.stButton > button {
        min-height: 3rem;
        border-radius: 14px;
        border: 2px solid #f1c27d;
        background: #fff;
        color: #67391f;
        font-weight: 700;
    }
    div.stButton > button:hover {
        border-color: #e88936;
        color: #9b4c16;
    }
    [data-testid="stMetricValue"] { color: #b85b20; }
    .kingdom-card {
        padding: 1rem 1.2rem;
        border: 2px solid #f5d6a5;
        border-radius: 18px;
        background: rgba(255,255,255,.85);
        margin: .25rem 0 .75rem;
    }
    .fraction-card {
        display: inline-block;
        min-width: 3.2rem;
        padding: .45rem .8rem;
        border: 2px solid #e8ad60;
        border-radius: 14px;
        background: #fffdf7;
        color: #713b24;
        font-size: 1.35rem;
        font-weight: 800;
        text-align: center;
    }
    .fraction-choice {
        padding: .8rem;
        border: 2px solid #e8ad60;
        border-radius: 18px;
        background: #fffdf7;
        color: #713b24;
        text-align: center;
    }
    .st-key-return_to_kingdom button {
        min-height: 3.5rem;
        font-size: 1.15rem;
    }
    .pizza-finale {
        margin: 1.5rem auto;
        padding: 1.25rem 1rem;
        max-width: 720px;
        border: 3px solid #f0bf64;
        border-radius: 28px;
        background: radial-gradient(circle at center, #fffdf6, #fff0cf);
        text-align: center;
        box-shadow: 0 12px 30px #9b5b2733;
        animation: finale-arrive .6s ease-out both;
    }
    .pizza-finale h2 {
        margin: .25rem 0;
        color: #854317;
        font-size: clamp(1.6rem, 5vw, 2.5rem);
    }
    .pizza-finale-visual {
        position: relative;
        display: grid;
        place-items: center;
        min-height: 320px;
    }
    .pizza-finale-visual .pizza-svg {
        width: min(72vw, 330px);
        filter: drop-shadow(0 8px 8px #75451644);
    }
    .pizza-finale-stamp {
        position: absolute;
        top: 50%;
        left: 50%;
        min-width: min(82%, 350px);
        padding: .5rem 1rem;
        border: 8px double #c52e25;
        border-radius: 20px;
        background: #fff9e9dd;
        color: #b82020;
        font-size: clamp(1.8rem, 6vw, 3.1rem);
        font-weight: 1000;
        line-height: 1.2;
        text-shadow: 0 2px #fff;
        box-shadow: 0 5px 12px #7c281c55;
        transform: translate(-50%, -50%) rotate(-12deg) scale(0);
        animation: pizza-stamp-pop .75s cubic-bezier(.18, .9, .3, 1.35) .2s forwards;
    }
    .pizza-finale-caption {
        margin: .25rem 0 .5rem;
        color: #75431f;
        font-size: 1.15rem;
        font-weight: 800;
    }
    @keyframes finale-arrive {
        from { opacity: 0; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes pizza-stamp-pop {
        0% { opacity: 0; transform: translate(-50%, -50%) rotate(-18deg) scale(2.8); }
        72% { opacity: 1; transform: translate(-50%, -50%) rotate(-10deg) scale(.9); }
        100% { opacity: 1; transform: translate(-50%, -50%) rotate(-12deg) scale(1); }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


ROOMS = [
    {
        "id": 1,
        "name": "피자 나누기 마을",
        "game": "불량 피자를 찾아라!",
        "goal": "전체를 똑같은 크기로 나누는 방법을 알아봐요.",
        "how": "피자 조각을 접시에 담아 겹쳐 보고, 회전하거나 뒤집어 맞춰 봐요.",
        "mission": "피자 5개를 살펴봐요.",
        "reward": "🥖 피자 반죽 조각",
        "emoji": "🏘️",
        "count": 5,
    },
    {
        "id": 2,
        "name": "분수 발견 연구소",
        "game": "분수의 비밀을 찾아라!",
        "goal": "분수, 분모, 분자의 뜻을 알고 분수를 읽고 써요.",
        "how": "그림을 보고 슬라이드마다 짧은 확인 문제를 풀어요.",
        "mission": "배움 슬라이드 5장을 살펴봐요.",
        "reward": "🔬 분수 탐험 배지",
        "emoji": "🔬",
        "count": 5,
    },
    {
        "id": 3,
        "name": "피자 셰프의 주문",
        "game": "주문받은 피자를 완성하라!",
        "goal": "분수만큼 피자 조각을 골라 색칠해요.",
        "how": "주문서의 분수를 보고 피자 조각을 눌러 선택한 뒤 확인해요.",
        "mission": "피자 주문 5개를 완성해요.",
        "reward": "🧀 맛있는 피자 토핑",
        "emoji": "👩‍🍳",
        "count": 5,
    },
    {
        "id": 4,
        "name": "분수 비교 경기장",
        "game": "분수 배틀!",
        "goal": "단위분수와 분모가 같은 분수의 크기를 비교해요.",
        "how": "피자 그림, 막대 그림, 분수 숫자 순서로 더 크거나 작은 분수를 골라요.",
        "mission": "분수 대결 10번에서 승리해요.",
        "reward": "✨ 황금 치즈",
        "emoji": "🏟️",
        "count": 10,
    },
    {
        "id": 5,
        "name": "분수 정렬 레이스",
        "game": "분수 배달 레이스!",
        "goal": "분수를 크기순으로 비교하고 차례대로 놓아요.",
        "how": "분수 카드를 빈칸으로 직접 드래그해 차례로 놓아요.",
        "mission": "배달 미션 5개를 완성해요.",
        "reward": "🏆 배달 트로피",
        "emoji": "🛵",
        "count": 5,
    },
    {
        "id": 6,
        "name": "피자 마스터 챌린지",
        "game": "최종 피자 마스터 시험!",
        "goal": "지금까지 배운 분수 실력을 모두 보여 줘요.",
        "how": "여러 가지 분수 문제를 풀어 마법 피자를 완성해요.",
        "mission": "마스터 문제 6개에 도전해요.",
        "reward": "👑 피자 마스터 인증",
        "emoji": "👑",
        "count": 6,
    },
]

PARTITION_QUESTIONS = [
    {"angles": [90, 90, 90, 90], "equal": True},
    {"angles": [60, 60, 60, 90, 90], "equal": False},
    {"angles": [60, 60, 60, 60, 60, 60], "equal": True},
    {"angles": [45, 45, 45, 45, 60, 60, 60], "equal": False},
    {"angles": [45, 45, 45, 45, 45, 45, 45, 45], "equal": True},
]

LESSON_SLIDES = [
    {
        "title": "1. 분수는 무엇일까요?",
        "text": "전체를 똑같이 나눈 것 중의 일부분을 나타내기 위해 쓰는 수를 분수라고 해요.",
        "parts": 4,
        "shaded": 1,
        "question": "분수는 어떤 것을 나타낼까요?",
        "options": [
            "똑같이 나눈 전체 중 일부",
            "피자의 이름",
            "나누지 않은 조각",
        ],
        "answer": "똑같이 나눈 전체 중 일부",
        "hint": "분수는 전체를 똑같이 나눈 뒤 그중 몇 부분인지 나타내요.",
    },
    {
        "title": "2. 분모 알아보기",
        "text": "분모는 아래에 있는 수로, 전체(1)를 똑같이 몇 조각으로 나누었는지(몇 등분했는지)를 뜻해요.",
        "parts": 4,
        "shaded": 3,
        "question": "3/4에서 분모는 무엇일까요?",
        "options": ["3", "4", "7"],
        "answer": "4",
        "hint": "분모는 전체를 똑같이 나눈 조각 수를 나타내요.",
    },
    {
        "title": "3. 분자 알아보기",
        "text": "분자는 위에 있는 수로, 전체를 똑같이 나눈 것 중에서 몇 부분을 나타내는지 뜻해요.",
        "parts": 4,
        "shaded": 3,
        "question": "3/4에서 분자는 무엇일까요?",
        "options": ["3", "4", "7"],
        "answer": "3",
        "hint": "분자는 전체 조각 중 몇 부분인지 나타내요.",
    },
    {
        "title": "4. 분수 읽기",
        "text": "분수는 아래에 있는 수를 먼저 읽고 위에 있는 수를 읽어요. 2/5는 ‘5분의 2’라고 읽어요.",
        "parts": 5,
        "shaded": 2,
        "question": "3/5를 올바르게 읽어 입력해 보세요.",
        "input_type": "reading",
        "answer": "5분의 3",
        "accepted_answers": ["5분의 3", "오분의 삼"],
        "hint": "분수에서 분모와 분자를 찾아 차례로 읽어 보세요.",
    },
    {
        "title": "5. 분수 쓰기",
        "text": "‘4분의 1’을 분수로 나타내면 1/4이에요. 분자는 위에, 분모는 아래에 써요.",
        "parts": 4,
        "shaded": 1,
        "question": "‘3분의 2’를 분수 모양으로 써 보세요.",
        "input_type": "fraction",
        "answer": (2, 3),
        "hint": "분자는 위에, 분모는 아래에 놓아 분수 모양으로 써 보세요.",
    },
]

COMPARISON_QUESTIONS = [
    {"a": (1, 2), "b": (1, 4), "kind": "unit"},
    {"a": (2, 5), "b": (4, 5), "kind": "same"},
    {"a": (1, 3), "b": (1, 6), "kind": "unit"},
    {"a": (3, 7), "b": (5, 7), "kind": "same"},
    {"a": (1, 8), "b": (1, 5), "kind": "unit"},
    {"a": (2, 6), "b": (5, 6), "kind": "same"},
    {"a": (1, 9), "b": (1, 4), "kind": "unit"},
    {"a": (3, 8), "b": (6, 8), "kind": "same"},
    {"a": (1, 7), "b": (1, 3), "kind": "unit"},
    {"a": (4, 9), "b": (7, 9), "kind": "same"},
]

SORT_QUESTIONS = [
    {"fractions": [(1, 2), (1, 4), (1, 3)], "direction": "small"},
    {"fractions": [(2, 5), (4, 5), (1, 5)], "direction": "large"},
    {"fractions": [(1, 8), (1, 3), (1, 6)], "direction": "small"},
    {"fractions": [(3, 7), (6, 7), (1, 7)], "direction": "large"},
    {"fractions": [(1, 5), (1, 2), (1, 4)], "direction": "large"},
]


def fraction_text(value):
    return f"{value[0]}/{value[1]}"


def fraction_value(value):
    return Fraction(value[0], value[1])


def make_comparison_questions():
    questions = []
    directions = ["large"] * 5 + ["small"] * 5
    representations = ["pizza"] * 3 + ["bar"] * 3 + ["number"] * 4
    random.shuffle(directions)
    for question, direction, representation in zip(
        COMPARISON_QUESTIONS, directions, representations
    ):
        left, right = question["a"], question["b"]
        if random.choice((False, True)):
            left, right = right, left
        questions.append(
            {
                "left": left,
                "right": right,
                "direction": direction,
                "representation": representation,
            }
        )
    return questions


interactive_component = components.declare_component(
    "fraction_explorer_ui",
    path=str(Path(__file__).parent / "components" / "fraction_explorer_ui"),
)


def interactive_ui(mode, key, default=None, **payload):
    return interactive_component(
        mode=mode,
        **payload,
        default=default,
        key=key,
    )


def pizza_svg(parts, shaded=0, angles=None, selected=None):
    """Create a consistent, detailed pizza illustration with accurately partitioned slices."""
    if angles is None:
        angles = [360 / parts] * parts
    selected = set(selected or [])
    cx = cy = radius = 100
    paths = []
    start = -90
    for index, angle in enumerate(angles):
        end = start + angle
        x1 = cx + radius * math.cos(math.radians(start))
        y1 = cy + radius * math.sin(math.radians(start))
        x2 = cx + radius * math.cos(math.radians(end))
        y2 = cy + radius * math.sin(math.radians(end))
        large_arc = 1 if angle > 180 else 0
        is_shaded = index in selected if selected else index < shaded
        fill = "#f4b942" if is_shaded else "#ffe9a8"
        paths.append(
            f'<path d="M {cx} {cy} L {x1:.2f} {y1:.2f} '
            f'A {radius} {radius} 0 {large_arc} 1 {x2:.2f} {y2:.2f} Z" '
            f'fill="{fill}" stroke="#9d4c25" stroke-width="3" stroke-linejoin="round"/>'
        )
        start = end
    toppings = (
        '<circle cx="72" cy="68" r="7" fill="#c94e36" stroke="#8c2f25" stroke-width="2"/>'
        '<circle cx="128" cy="78" r="7" fill="#c94e36" stroke="#8c2f25" stroke-width="2"/>'
        '<circle cx="97" cy="132" r="7" fill="#c94e36" stroke="#8c2f25" stroke-width="2"/>'
        '<circle cx="77" cy="110" r="5" fill="#263e30"/>'
        '<circle cx="119" cy="119" r="5" fill="#263e30"/>'
        '<path d="M 99 53 q 12 0 11 10 q -1 8 -11 8 q -10 0 -11 -8 q -1 -10 11 -10Z" '
        'fill="#e7d4a3" stroke="#ad8054" stroke-width="2"/>'
        '<path d="M 99 56 v 12" stroke="#ad8054" stroke-width="2"/>'
        '<circle cx="100" cy="100" r="3" fill="#fbf0d1"/>'
    )
    return (
        '<div style="text-align:center">'
        '<svg width="210" height="210" viewBox="0 0 200 200" '
        'role="img" aria-label="피자 조각 그림">'
        '<circle cx="100" cy="100" r="98" fill="#d79545" stroke="#8f441f" stroke-width="4"/>'
        '<circle cx="100" cy="100" r="92" fill="#f3c47b" stroke="#e9a653" stroke-width="3"/>'
        + "".join(paths)
        + toppings
        + '<circle cx="100" cy="100" r="99" fill="none" stroke="#8f441f" stroke-width="4"/>'
        "</svg></div>"
    )


def show_pizza(parts, shaded=0, angles=None, selected=None):
    st.markdown(
        pizza_svg(parts, shaded=shaded, angles=angles, selected=selected),
        unsafe_allow_html=True,
    )


def show_fraction_card(value):
    numerator, denominator = value
    st.markdown(
        f'<div class="fraction-card">{numerator}<br><span style="border-top:2px solid #e8ad60">'
        f'{denominator}</span></div>',
        unsafe_allow_html=True,
    )


def initialize_game():
    if "game" not in st.session_state:
        st.session_state.game = {
            "started": False,
            "current_room": None,
            "completed": [],
            "started_rooms": [],
            "rewards": [],
            "progress": {str(room["id"]): 0 for room in ROOMS},
            "feedback": {},
            "scores": {str(room["id"]): 0 for room in ROOMS},
            "selections": [],
            "sort_order": [],
            "sort_slots": [None, None, None],
            "master_choices": {},
            "master_selections": [],
            "master_sort_slots": [None, None, None],
            "comparison_questions": None,
            "compare_selection": None,
            "map_revision": 0,
            "last_component_events": {},
            "partition_states": {},
            "celebration_pending": False,
        }
    game = st.session_state.game
    game.setdefault("sort_slots", [None, None, None])
    game.setdefault("master_choices", {})
    game.setdefault("master_selections", [])
    game.setdefault("master_sort_slots", [None, None, None])
    game.setdefault("comparison_questions", None)
    game.setdefault("compare_selection", None)
    game.setdefault("compare_selections", {})
    game.setdefault("map_revision", 0)
    game.setdefault("last_component_events", {})
    game.setdefault("partition_states", {})


def room_complete(room_id):
    game = st.session_state.game
    return room_id in game["completed"]


def complete_room(room_id):
    game = st.session_state.game
    if room_id not in game["completed"]:
        game["completed"].append(room_id)
        reward = ROOMS[room_id - 1]["reward"]
        game["rewards"].append(reward)
        game["celebration_pending"] = True


def advance_room(room_id):
    game = st.session_state.game
    index = game["progress"][str(room_id)]
    total = ROOMS[room_id - 1]["count"]
    game["feedback"].pop(room_id, None)
    if index + 1 >= total:
        complete_room(room_id)
    else:
        game["progress"][str(room_id)] += 1
        if room_id == 3:
            game["selections"] = []
        if room_id == 1:
            game["partition_states"] = {}
        if room_id == 5:
            game["sort_order"] = []
            game["sort_slots"] = [None, None, None]
        if room_id == 4:
            game["compare_selections"].pop(str(index), None)
        if room_id == 6:
            game["master_choices"].pop(str(index), None)
            game["master_selections"] = []
            game["master_sort_slots"] = [None, None, None]


def show_feedback(room_id):
    feedback = st.session_state.game["feedback"].get(room_id)
    if not feedback:
        return False
    if feedback["correct"]:
        st.success(f"🎉 잘했어요! {feedback['message']}")
        if st.button("다음 미션 ➜", key=f"continue_{room_id}"):
            advance_room(room_id)
            st.rerun()
    else:
        st.info(f"💡 다시 생각해 봐요. {feedback['message']}")
        if st.button("다시 도전하기", key=f"retry_{room_id}"):
            st.session_state.game["feedback"].pop(room_id, None)
            st.rerun()
    return True


def submit_feedback(room_id, correct, message):
    game = st.session_state.game
    game["feedback"][room_id] = {"correct": correct, "message": message}
    if correct:
        game["scores"][str(room_id)] += 1


def get_room(room_id):
    return ROOMS[room_id - 1]


def reset_room(room_id):
    game = st.session_state.game
    game["completed"].remove(room_id)
    game["rewards"].remove(ROOMS[room_id - 1]["reward"])
    game["progress"][str(room_id)] = 0
    game["scores"][str(room_id)] = 0
    game["feedback"].pop(room_id, None)
    if room_id not in game["started_rooms"]:
        game["started_rooms"].append(room_id)
    if room_id == 3:
        game["selections"] = []
    if room_id == 1:
        game["partition_states"] = {}
    if room_id == 5:
        game["sort_order"] = []
        game["sort_slots"] = [None, None, None]
    if room_id == 6:
        game["master_choices"] = {}
        game["master_selections"] = []
        game["master_sort_slots"] = [None, None, None]
    if room_id == 4:
        game["comparison_questions"] = make_comparison_questions()
        game["compare_selections"] = {}


initialize_game()
game = st.session_state.game


def render_sidebar():
    completed_count = len(game["completed"])
    st.sidebar.title("🍕 탐험 현황")
    st.sidebar.write(f"완료한 방 **{completed_count} / 6**")
    st.sidebar.progress(completed_count / 6)
    st.sidebar.metric("모은 별 점수", sum(game["scores"].values()))
    st.sidebar.subheader("내가 모은 보상")
    if game["rewards"]:
        for reward in game["rewards"]:
            st.sidebar.write(reward)
    else:
        st.sidebar.caption("첫 번째 방을 완료하고 보상을 모아 봐요!")
    if game["completed"] == [1, 2, 3, 4, 5, 6] or len(game["completed"]) == 6:
        st.sidebar.success("마법 피자 완성! 👑")


def render_pizza_celebration():
    st.markdown(
        f"""
        <section class="pizza-finale" role="status" aria-label="모든 방 미션 완료">
            <h2>🎉 모든 방 미션 클리어! 🎉</h2>
            <div class="pizza-finale-visual">
                {pizza_svg(6, shaded=6)}
                <div class="pizza-finale-stamp">🍕<br>피자 완성!</div>
            </div>
            <p class="pizza-finale-caption">분수 탐험대와 함께 마법 피자를 완성했어요!</p>
        </section>
        """,
        unsafe_allow_html=True,
    )


def render_welcome():
    st.markdown("<br>", unsafe_allow_html=True)
    st.title("🍕 분수 탐험대")
    st.header("피자 왕국을 구하라!")
    st.markdown(
        """
        <div class="kingdom-card">
        <h3>안녕, 꼬마 탐험가!</h3>
        피자 왕국의 마법 피자가 조각조각 흩어졌어요.<br>
        여섯 개의 방에서 분수 미션을 해결하고 피자를 다시 완성해 주세요!
        </div>
        """,
        unsafe_allow_html=True,
    )
    left, center, right = st.columns([1, 1, 1])
    with center:
        show_pizza(6, shaded=4)
        st.markdown("### 👩‍🍳 셰프 피오가 기다리고 있어요!")
        st.write("그림을 보고, 직접 눌러 보고, 틀려도 다시 도전하면 돼요.")
        if st.button("모험 시작하기 🚀", type="primary", use_container_width=True):
            game["started"] = True
            st.rerun()
    st.caption("진행 상황과 보상은 이 브라우저의 게임 세션에 저장돼요.")


def render_map():
    st.title("🗺️ 피자 왕국 지도")
    st.write("1단계부터 6단계까지 순서는 지도에서 확인하고, 원하는 방을 자유롭게 선택해요!")
    completed_count = len(game["completed"])
    st.progress(completed_count / 6, text=f"탐험 진행도: {completed_count} / 6개 방")
    st.markdown("### 🧑‍🍳 셰프 피오: “어느 방부터 가 볼까요?”")
    map_event = interactive_ui(
        "map",
        key=f"kingdom_pizza_map_{game['map_revision']}",
        default=None,
        rooms=[
            {
                "id": room["id"],
                "name": room["name"],
                "completed": room["id"] in game["completed"],
            }
            for room in ROOMS
        ],
    )
    if isinstance(map_event, dict) and map_event.get("room_id"):
        game["current_room"] = int(map_event["room_id"])
        game["map_revision"] += 1
        st.rerun()
    st.caption("번호가 학습 단계예요. 모든 방에 언제든 들어갈 수 있고, ⭐는 완료한 방이에요.")
    if len(game["completed"]) == len(ROOMS):
        render_pizza_celebration()


def render_room_intro(room):
    room_id = room["id"]
    is_lesson = room_id == 2
    st.title(f"{room['emoji']} ROOM {room_id:02}. {room['name']}")
    st.header(room["game"])
    st.markdown(
        f"""
        <div class="kingdom-card">
        <h3>🧑‍🍳 셰프 피오의 {'배움 안내' if is_lesson else '미션 안내'}</h3>
        <p><b>오늘의 목표:</b> {room['goal']}</p>
        <p><b>하는 방법:</b> {room['how']}</p>
        <p><b>오늘의 미션:</b> {room['mission']}</p>
        <p><b>성공 보상:</b> {room['reward']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if is_lesson:
        st.info("게임 대신 슬라이드로 차근차근 배워요. 확인 문제를 맞히면 다음 장으로 넘어가요.")
    if st.button("학습 시작하기 📖" if is_lesson else "게임 시작하기 🎮", type="primary"):
        if room_id not in game["started_rooms"]:
            game["started_rooms"].append(room_id)
        st.rerun()


def render_room_completion(room):
    st.title(f"🎉 ROOM {room['id']:02} 미션 완료!")
    st.success(f"정말 잘했어요! {room['name']}의 미션을 모두 완료했어요! ✨")
    st.markdown(f"### 🎁 보상 획득: {room['reward']}")
    st.write("해결한 문제를 확인해 보고, 왕국 지도로 돌아가 다음 모험을 이어 가요.")
    if room["id"] == 1:
        st.markdown(
            """
            <div class="kingdom-card">
                <h3>분수로 나타내려면 어떻게 해야 할까요?</h3>
                <p>하나의 전체를 <strong>똑같은 크기로 나누어야 해요.</strong></p>
                <ul>
                    <li>조각의 크기가 모두 같으면 분수로 나타낼 수 있어요.</li>
                    <li>조각의 크기가 서로 다르면 분수로 나타낼 수 없어요.</li>
                </ul>
                <p><strong>분수는 하나의 전체를 똑같은 크기로 나눈 것 중의 몇 부분을 나타내는 수예요.</strong></p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    result_columns = st.columns(3)
    result_columns[0].metric("해결한 문제", f"{room['count']} / {room['count']}")
    result_columns[1].metric("정답 수", game["scores"][str(room["id"])])
    result_columns[2].metric("획득 보상", "완료!" if room_complete(room["id"]) else "준비 중")
    if len(game["completed"]) == len(ROOMS):
        render_pizza_celebration()
        st.write(f"전체 별 점수: **{sum(game['scores'].values())}점**")
    elif room["id"] == 6:
        st.markdown("## ✨ 피자 마스터 미션 통과! ✨")
        show_pizza(6, shaded=6)
        st.write("모든 방 미션을 완료하면 마법 피자가 완성돼요!")
    with st.columns([1, 2, 1])[2]:
        if st.button("다시 연습하기 🔁", key=f"replay_{room['id']}"):
            reset_room(room["id"])
            st.rerun()
    st.markdown("---")
    if st.button(
        "왕국으로 돌아가기 🗺️",
        key="return_to_kingdom",
        type="primary",
        use_container_width=True,
    ):
        game["current_room"] = None
        game["map_revision"] += 1
        st.rerun()


def room_header(room):
    st.title(f"{room['emoji']} ROOM {room['id']:02}. {room['name']}")
    st.caption(f"🧑‍🍳 셰프 피오: {room['goal']}")
    index = game["progress"][str(room["id"])]
    st.progress(index / room["count"], text=f"미션 진행: {min(index + 1, room['count'])} / {room['count']}")


def render_room_1():
    room = get_room(1)
    room_header(room)
    index = game["progress"]["1"]
    if index >= room["count"]:
        return
    question = PARTITION_QUESTIONS[index]
    angles = question["angles"]
    st.subheader(f"문제 {index + 1}: 피자 한 판이 똑같이 나누어졌을까요?")
    st.caption("조각을 접시에 옮겨 겹쳐 보세요. 포개진 조각은 다시 선택해 분리하거나 회전·반전할 수 있어요.")
    state = game["partition_states"].get(str(index), {})
    feedback = game["feedback"].get(1)
    event = interactive_ui(
        "partition",
        key=f"partition_drag_{index}",
        default=None,
        angles=angles,
        locations=state.get("locations"),
        rotations=state.get("rotations"),
        flips=state.get("flips"),
        selected=state.get("selected"),
        feedback=feedback if feedback and not feedback["correct"] else None,
    )
    should_rerun = False
    if isinstance(event, dict) and event.get("token"):
        event_key = f"room1_{index}"
        if game["last_component_events"].get(event_key) != event["token"]:
            game["last_component_events"][event_key] = event["token"]
            if feedback and not feedback["correct"]:
                game["feedback"].pop(1, None)
                should_rerun = True
            if event.get("action") == "reset":
                game["partition_states"].pop(str(index), None)
                should_rerun = True
            elif event.get("action") in ("move", "rotate", "flip", "select"):
                next_state = {
                    "locations": event.get("locations"),
                    "rotations": event.get("rotations"),
                    "flips": event.get("flips"),
                    "selected": event.get("selected"),
                }
                if next_state != state:
                    game["partition_states"][str(index)] = next_state
                    should_rerun = True
    if should_rerun:
        st.rerun()

    feedback = game["feedback"].get(1)
    if feedback and feedback["correct"]:
        st.success(f"✅ {feedback['message']}")
        if st.button("다음 문제 ➜", key="continue_partition"):
            advance_room(1)
            st.rerun()
        return
    if feedback:
        st.error("❗ 다시 한번 조각들을 겹쳐 비교해 볼까요?")

    same, different = st.columns(2)
    if same.button("같아요", key=f"partition_same_{index}", use_container_width=True):
        correct = question["equal"]
        message = (
            "정답이에요! 피자 조각의 크기가 모두 같아요!"
            if correct
            else "이번 피자는 조각의 크기가 서로 달라요."
        )
        submit_feedback(1, correct, message)
        st.rerun()
    if different.button("달라요", key=f"partition_different_{index}", use_container_width=True):
        correct = not question["equal"]
        message = (
            "잘 찾았어요! 서로 다른 크기의 조각이 있어요!"
            if correct
            else "정답이에요! 피자 조각의 크기가 모두 같아요."
        )
        submit_feedback(1, correct, message)
        st.rerun()


def render_room_2():
    room = get_room(2)
    room_header(room)
    if show_feedback(2):
        return
    index = game["progress"]["2"]
    if index >= len(LESSON_SLIDES):
        return
    slide = LESSON_SLIDES[index]
    st.subheader(slide["title"])
    st.info(slide["text"])
    image_col, lesson_col = st.columns([1, 2])
    with image_col:
        show_pizza(slide["parts"], shaded=slide["shaded"])
        show_fraction_card((slide["shaded"], slide["parts"]))
    with lesson_col:
        st.markdown("### 🧠 기억해요")
        if index == 1:
            st.markdown(
                "**분모란?** 아래에 있는 수로, 전체(1)를 똑같이 몇 조각으로 나누었는지 "
                "(몇 등분했는지)를 뜻해요.\n\n"
                "3/4에서 **4가 분모**예요. 피자 한 판을 똑같이 4조각으로 나누었다는 뜻이에요."
            )
        elif index == 2:
            st.markdown(
                "**분자란?** 위에 있는 수로, 전체를 똑같이 나눈 것 중에서 몇 부분을 나타내는지 뜻해요.\n\n"
                "3/4에서 **3이 분자**예요. 4조각 중 3조각을 나타내요."
            )
        elif index == 3:
            st.markdown("아래 수를 먼저 읽고 위 수를 읽어요. 예: 2/5 → **5분의 2**")
        elif index == 4:
            st.markdown("‘4분의 1’은 분자 1을 위에, 분모 4를 아래에 써서 **1/4**이에요.")
        else:
            st.markdown("전체를 똑같이 나눈 것 중의 일부분을 분수로 나타내요.")
    st.markdown("---")
    st.markdown(f"### ✅ 확인해 볼까요? {slide['question']}")
    answer = None
    if slide.get("input_type") == "reading":
        answer = st.text_input(
            "분수 읽기",
            key=f"lesson_reading_{index}",
            placeholder="분수 읽기를 입력해 보세요",
        )
    elif slide.get("input_type") == "fraction":
        _, fraction_col, _ = st.columns([2, 1, 2])
        with fraction_col:
            numerator_answer = st.text_input(
                "분자 입력",
                key=f"lesson_numerator_{index}",
                placeholder="분자",
                label_visibility="collapsed",
            )
            st.markdown(
                '<div style="border-top:3px solid #a9572b;margin:.15rem 0"></div>',
                unsafe_allow_html=True,
            )
            denominator_answer = st.text_input(
                "분모 입력",
                key=f"lesson_denominator_{index}",
                placeholder="분모",
                label_visibility="collapsed",
            )
        answer = (numerator_answer.strip(), denominator_answer.strip())
    else:
        answer = st.radio(
            "정답을 골라 주세요",
            slide["options"],
            index=None,
            key=f"lesson_answer_{index}",
            horizontal=True,
        )
    if st.button("정답 확인하기", key=f"lesson_submit_{index}"):
        is_empty = not answer or (
            isinstance(answer, tuple) and not all(answer)
        )
        if is_empty:
            st.warning("먼저 답을 입력하거나 골라 주세요.")
        else:
            if slide.get("input_type") == "reading":
                accepted_answers = slide.get("accepted_answers", [slide["answer"]])
                correct = "".join(answer.split()) in {
                    "".join(value.split()) for value in accepted_answers
                }
            elif slide.get("input_type") == "fraction":
                correct = answer == (
                    str(slide["answer"][0]),
                    str(slide["answer"][1]),
                )
            else:
                correct = answer == slide["answer"]
            message = "정확해요! 다음 슬라이드로 가요." if correct else slide["hint"]
            submit_feedback(2, correct, message)
            st.rerun()


ORDERS = [
    (1, 2),
    (2, 3),
    (3, 4),
    (4, 5),
    (3, 5),
]


def apply_pizza_selection(selection, state_key, event_key, piece_count):
    if (
        not isinstance(selection, dict)
        or selection.get("action") != "toggle"
        or not isinstance(selection.get("token"), str)
        or game["last_component_events"].get(event_key) == selection["token"]
    ):
        return False
    game["last_component_events"][event_key] = selection["token"]
    piece = selection.get("piece")
    if isinstance(piece, int) and 0 <= piece < piece_count:
        selected = set(game[state_key])
        if piece in selected:
            selected.remove(piece)
        else:
            selected.add(piece)
        game[state_key] = sorted(selected)
        return True
    return False


def render_room_3():
    room = get_room(3)
    room_header(room)
    if show_feedback(3):
        return
    index = game["progress"]["3"]
    numerator, denominator = ORDERS[index]
    st.subheader(f"🧾 주문 {index + 1}")
    st.markdown(f"### 주문서: 피자 **{numerator}/{denominator}** 만큼 색칠해 주세요!")
    st.caption("피자 조각을 눌러 색칠하고, 다시 누르면 취소할 수 있어요.")
    selection = interactive_ui(
        "pizza_select",
        key=f"pizza_order_{index}",
        default={"selected": game["selections"]},
        parts=denominator,
        selected=game["selections"],
    )
    if apply_pizza_selection(
        selection,
        "selections",
        f"room3_{index}",
        denominator,
    ):
        st.rerun()
    if st.button("주문 확인하기 🍕", key=f"order_submit_{index}", type="primary"):
        correct = len(game["selections"]) == numerator
        if correct:
            message = f"전체 {denominator}조각 중 {numerator}조각을 골라 {numerator}/{denominator}을 만들었어요!"
        else:
            message = "주문서의 분모는 전체 조각 수, 분자는 색칠할 조각 수를 나타내요. 선택한 조각을 다시 세어 보세요."
        submit_feedback(3, correct, message)
        st.rerun()


def render_room_4():
    room = get_room(4)
    room_header(room)
    if show_feedback(4):
        return
    index = game["progress"]["4"]
    if game["comparison_questions"] is None:
        game["comparison_questions"] = make_comparison_questions()
    question = game["comparison_questions"][index]
    left_fraction = question["left"]
    right_fraction = question["right"]
    direction = question["direction"]
    target_text = "더 큰" if direction == "large" else "더 작은"
    st.subheader(f"⚔️ 대결 {index + 1}: 두 분수 중 {target_text} 분수는 무엇일까요?")
    selection = interactive_ui(
        "compare",
        key=f"fraction_compare_{index}",
        default={"side": None},
        left=left_fraction,
        right=right_fraction,
        representation=question["representation"],
        prompt=f"두 분수 중 {target_text} 분수는 무엇일까요?",
        selected=game["compare_selections"].get(str(index)),
    )
    if isinstance(selection, dict) and selection.get("side") in ("left", "right"):
        if game["compare_selections"].get(str(index)) != selection["side"]:
            game["compare_selections"][str(index)] = selection["side"]
            st.rerun()
    if st.button("결과 확인하기", key=f"compare_submit_{index}", type="primary"):
        answer = game["compare_selections"].get(str(index))
        if answer is None:
            st.warning("분수나 그림을 눌러 먼저 선택해 주세요.")
        else:
            is_left_larger = fraction_value(left_fraction) > fraction_value(right_fraction)
            correct_side = "left" if is_left_larger else "right"
            if direction == "small":
                correct_side = "right" if is_left_larger else "left"
            correct = answer == correct_side
            correct_fraction = left_fraction if correct_side == "left" else right_fraction
            other_fraction = right_fraction if correct_side == "left" else left_fraction
            comparison_result = "더 커요" if direction == "large" else "더 작아요"
            if correct_fraction[1] == other_fraction[1]:
                reason = (
                    f"분모가 {correct_fraction[1]}로 같고, "
                    f"분자가 {'더 커서' if direction == 'large' else '더 작아서'} "
                    f"{fraction_text(correct_fraction)}이(가) {comparison_result}."
                )
            elif correct_fraction[0] == other_fraction[0] == 1:
                reason = (
                    f"둘 다 1조각씩이에요. 똑같이 나눈 조각 수가 "
                    f"{'적을수록' if direction == 'large' else '많을수록'} "
                    f"한 조각은 {comparison_result}."
                )
            else:
                reason = (
                    f"{fraction_text(correct_fraction)}은(는) 전체 중 "
                    f"{correct_fraction[0]}조각이고, {fraction_text(other_fraction)}보다 "
                    f"{comparison_result}."
                )
            if correct:
                message = f"정답이에요! 정말 잘 비교했어요! {reason}"
            elif correct_fraction[1] == other_fraction[1]:
                message = "분모가 같을 때는 분자가 큰 분수가 더 커요. 분수의 크기를 다시 비교해 봐요."
            elif correct_fraction[0] == other_fraction[0] == 1:
                message = "단위분수는 분모가 작을수록 한 조각의 크기가 커요. 그림을 다시 살펴봐요."
            else:
                message = "두 분수의 크기를 그림과 수를 활용해 다시 비교해 봐요."
            submit_feedback(4, correct, message)
            st.rerun()


def render_room_5():
    room = get_room(5)
    room_header(room)
    if show_feedback(5):
        return
    index = game["progress"]["5"]
    question = SORT_QUESTIONS[index]
    fractions = question["fractions"]
    direction = question["direction"]
    ordered = sorted(
        range(len(fractions)),
        key=lambda item: fraction_value(fractions[item]),
        reverse=direction == "large",
    )
    direction_text = "큰" if direction == "large" else "작은"
    st.subheader(f"🛵 배달 {index + 1}: {direction_text} 분수부터 차례로 놓아요!")
    st.caption("위의 분수 카드를 아래 빈칸으로 직접 드래그해 배치해 보세요.")
    slots = game["sort_slots"]
    if len(slots) != len(fractions):
        slots = [None] * len(fractions)
        game["sort_slots"] = slots
    result = interactive_ui(
        "sort",
        key=f"fraction_sort_{index}",
        default={"slots": slots},
        fractions=fractions,
        slots=slots,
    )
    if (
        isinstance(result, dict)
        and isinstance(result.get("slots"), list)
        and result["slots"] != game["sort_slots"]
    ):
        game["sort_slots"] = result["slots"]
        st.rerun()
    if st.button("정렬 결과 확인하기", key=f"sort_submit_{index}", type="primary"):
        current_order = game["sort_slots"]
        if any(item is None for item in current_order):
            st.warning("모든 빈칸에 분수 카드를 배치해 주세요.")
        else:
            ordered_answer = [int(item) for item in current_order]
            correct = ordered_answer == ordered
            if len({value[1] for value in fractions}) == 1:
                hint = "분모가 같을 때는 분자가 클수록 분수의 크기가 커요. 순서를 다시 비교해 봐요."
            elif all(value[0] == 1 for value in fractions):
                hint = "단위분수는 분모가 작을수록 한 조각의 크기가 커요. 순서를 다시 살펴봐요."
            else:
                hint = "각 분수의 크기를 비교해 순서를 다시 생각해 봐요."
            message = "크기순으로 잘 정렬했어요!" if correct else hint
            submit_feedback(5, correct, message)
            st.rerun()


def master_questions():
    return [
        {
            "title": "1. 똑같이 나눈 피자",
            "text": "어느 피자가 똑같이 나누어졌을까요?",
            "options": ["왼쪽 피자", "오른쪽 피자"],
            "answer": "right",
            "kind": "partition",
        },
        {
            "title": "2. 분모 찾기",
            "text": "피자 5조각 중 3조각을 골랐어요. 분모는 얼마일까요?",
            "options": ["3", "5", "8"],
            "answer": "5",
            "kind": "denominator",
        },
        {
            "title": "3. 분수 읽기",
            "text": "2/3은 어떻게 읽을까요?",
            "options": ["2분의 3", "3분의 2", "3과 2"],
            "answer": "3분의 2",
            "kind": "reading",
        },
        {
            "title": "4. 분수만큼 색칠하기",
            "text": "피자 4조각 중 3조각을 직접 색칠해 분수를 만들어 보세요.",
            "options": ["1/4", "3/4", "4/3"],
            "answer": "3/4",
            "kind": "coloring",
        },
        {
            "title": "5. 더 큰 분수 고르기",
            "text": "어느 분수가 더 클까요?",
            "options": ["2/6", "5/6"],
            "answer": "right",
            "kind": "compare",
        },
        {
            "title": "6. 분수 카드 정렬",
            "text": "가장 작은 분수부터 순서대로 놓은 것은 무엇일까요?",
            "options": [
                "1/4 → 1/3 → 1/2",
                "1/2 → 1/3 → 1/4",
                "1/3 → 1/4 → 1/2",
            ],
            "answer": "1/4 → 1/3 → 1/2",
            "kind": "sorting",
        },
    ]


def render_room_6():
    room = get_room(6)
    room_header(room)
    if show_feedback(6):
        return
    index = game["progress"]["6"]
    question = master_questions()[index]
    st.subheader(question["title"])
    st.markdown(f"### {question['text']}")
    selected = game["master_choices"].get(str(index))
    if question["kind"] == "partition":
        answer = interactive_ui(
            "partition_choice",
            key=f"master_partition_{index}",
            default={"side": None},
            prompt="조각이 모두 같은 크기로 나뉜 피자를 눌러요.",
            selected=selected,
            choices=[
                {"side": "left", "label": "왼쪽 피자", "angles": [45, 135, 90, 90]},
                {"side": "right", "label": "오른쪽 피자", "angles": [90, 90, 90, 90]},
            ],
        )
        answer = answer.get("side") if isinstance(answer, dict) else None
    elif question["kind"] == "coloring":
        answer = interactive_ui(
            "pizza_select",
            key=f"master_pizza_{index}",
            default={"selected": game["master_selections"]},
            parts=4,
            selected=game["master_selections"],
        )
        if apply_pizza_selection(
            answer,
            "master_selections",
            f"master_coloring_{index}",
            4,
        ):
            st.rerun()
    elif question["kind"] == "compare":
        answer = interactive_ui(
            "compare",
            key=f"master_compare_{index}",
            default={"side": None},
            left=(2, 6),
            right=(5, 6),
            representation="pizza",
            prompt="두 분수 중 더 큰 분수 그림을 눌러요.",
            selected=selected,
        )
        answer = answer.get("side") if isinstance(answer, dict) else None
    elif question["kind"] == "sorting":
        slots = game["master_sort_slots"]
        answer = interactive_ui(
            "sort",
            key=f"master_sort_{index}",
            default={"slots": slots},
            fractions=[(1, 2), (1, 4), (1, 3)],
            slots=slots,
        )
        if (
            isinstance(answer, dict)
            and isinstance(answer.get("slots"), list)
            and answer["slots"] != game["master_sort_slots"]
        ):
            game["master_sort_slots"] = answer["slots"]
            st.rerun()
    else:
        answer = interactive_ui(
            "choice",
            key=f"master_choice_{index}",
            default={"option": None},
            options=question["options"],
            prompt="분수 그림을 보고 알맞은 답을 직접 눌러요.",
            selected=selected,
        )
        answer = answer.get("option") if isinstance(answer, dict) else None
    if question["kind"] in ("partition", "compare") and answer in ("left", "right"):
        if game["master_choices"].get(str(index)) != answer:
            game["master_choices"][str(index)] = answer
            st.rerun()
    elif question["kind"] not in ("coloring", "sorting") and answer is not None:
        if game["master_choices"].get(str(index)) != answer:
            game["master_choices"][str(index)] = answer
            st.rerun()
    if st.button("마스터 정답 확인하기", key=f"master_submit_{index}"):
        if question["kind"] == "coloring":
            correct = len(game["master_selections"]) == 3
            missing_answer = False
        elif question["kind"] == "sorting":
            slots = game["master_sort_slots"]
            missing_answer = any(item is None for item in slots)
            correct = not missing_answer and [int(item) for item in slots] == [1, 2, 0]
        else:
            answer = game["master_choices"].get(str(index))
            missing_answer = answer is None
            correct = answer == question["answer"]
        if missing_answer:
            st.warning("피자 조각, 분수, 또는 카드를 먼저 선택해 주세요.")
        else:
            hints = {
                "partition": "조각의 개수가 아니라 조각의 크기가 같은지 살펴봐요.",
                "denominator": "분모는 전체를 똑같이 나눈 부분의 수예요.",
                "reading": "분모를 먼저 읽고 분자를 이어 읽어 보세요.",
                "coloring": "분모는 전체 조각 수, 분자는 색칠한 조각 수예요.",
                "compare": "분모가 같으면 분자가 큰 분수가 더 커요.",
                "sorting": "단위분수는 분모가 클수록 한 조각의 크기가 작아요.",
            }
            message = (
                "정답이에요! 분수 마스터에 가까워지고 있어요."
                if correct
                else hints[question["kind"]]
            )
            submit_feedback(6, correct, message)
            st.rerun()


def render_selected_room():
    room_id = game["current_room"]
    if st.button("← 왕국 지도", key="back_to_map"):
        game["current_room"] = None
        game["map_revision"] += 1
        st.rerun()
    room = get_room(room_id)
    if room_complete(room_id):
        render_room_completion(room)
        return
    if room_id not in game["started_rooms"]:
        render_room_intro(room)
        return
    renderers = {
        1: render_room_1,
        2: render_room_2,
        3: render_room_3,
        4: render_room_4,
        5: render_room_5,
        6: render_room_6,
    }
    renderers[room_id]()


render_sidebar()
if not game["started"]:
    render_welcome()
elif game["current_room"] is None:
    render_map()
else:
    render_selected_room()

if game["celebration_pending"]:
    game["celebration_pending"] = False
    st.balloons()
