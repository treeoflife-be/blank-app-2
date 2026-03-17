import streamlit as st

# --- 개인정보 페이지 기본 템플릿 ---
st.set_page_config(page_title="나의 소개 페이지", layout="wide")

st.title("2026-1 수논논 테스트")
st.subheader("반갑습니다. 함믿음입니다.")

# 1. 프로필
with st.container():
    col1, col2 = st.columns([1, 2])
    with col1:
        st.write("잘 부탁드려요🙇")
    with col2:
        st.markdown("### 이름")
        st.write("함믿음")  # 여기에 이름 변경
        st.markdown("### 직업 / 역할")
        st.write("인천대 수학교육과 3학년 학생")  # 여기에 직업 변경
        st.markdown("### 연령")
        st.write("2000년생 할저씨")
        st.markdown("### 위치")
        st.write("경기 이천, 대한민국")  # 여기에 위치 변경

st.markdown("---")

# 2. 소개
st.header("About Me😵‍💫")
st.write("현재 상태가 안좋아 학교를 출석을 잘 못하고 있습니다. 그래도 최대한 빠르게 복귀해보려 하겠으며, 강의에 대한 이해엔 무리가 없도록 해보겠습니다.")

# 3. 스킬
st.header("관심사📚")
skills = ["(임상)심리학", "수학교육학", "스포츠학", "드라마틱한 노래", "요리", "and etc.."]  # 필요시 변경
for skill in skills:
    st.markdown(f"- {skill}")
