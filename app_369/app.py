import streamlit as st

# 1. 페이지 설정
st.set_page_config(page_title="모임 회비 관리 계산기", layout="centered")

# 2. 주황색 스타일 강제 지정 (CSS)
# 버튼, 슬라이더, 입력창 포커스 색상을 모두 주황색으로 바꿉니다.
st.markdown("""
    <style>
    /* 전체 배경 및 텍스트 폰트 조절 */
    .main {
        background-color: #ffffff;
    }
    
    /* 주황색 Submit 버튼 */
    div.stButton > button:first-child {
        background-color: #FF7F27 !important;
        color: white !important;
        border: none !important;
        border-radius: 5px;
        height: 3em;
        width: 100%;
        font-weight: bold;
    }
    
    /* 회색 Clear 버튼 */
    div.stButton > button:last-child {
        background-color: #E0E0E5 !important;
        color: black !important;
        border: none !important;
    }

    /* 슬라이더 주황색 고정 */
    .stSlider [data-baseweb="slider"] div {
        background-color: #FF7F27 !important;
    }
    
    /* 입력창 테두리 주황색 효과 */
    input:focus {
        border-color: #FF7F27 !important;
        box-shadow: 0 0 0 0.2rem rgba(255, 127, 39, 0.25) !important;
    }
    </style>
    """, unsafe_allow_html=True)

# 3. 타이틀 및 UI 구성
st.title("모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

col1, col2 = st.columns(2)

with col1:
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    num_people = st.number_input("인원 수 (명)", min_value=1, value=4)
    # 슬라이더 조절 시 실시간 반영
    tip_ratio = st.slider("팁/서비스 비율 (%)", 0, 20, 10)

# 계산식
total_with_tip = int(total_amount * (1 + tip_ratio / 100))
per_person = int(total_with_tip / num_people)

with col2:
    # 결과창 (천단위 콤마 추가)
    st.text_input("1인당 금액 (원)", value=f"{per_person:,}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{total_with_tip:,}", disabled=True)

st.write("---")

# 4. 하단 버튼 배치
btn_left, btn_right = st.columns(2)
with btn_left:
    if st.button("Clear"):
        st.rerun()

with btn_right:
    # 버튼 이름을 Submit으로 설정
    if st.button("Submit"):
        st.success(f"계산이 완료되었습니다! 1인당 {per_person:,}원입니다.")