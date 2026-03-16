import streamlit as st

st.title("안녕하세요! 스트림릿 테스트입니다.")
st.write("이 화면이 보인다면 성공적으로 연결된 것입니다!")

# 숫자를 입력받는 간단한 기능
number = st.slider("숫자를 골라보세요", 0, 100)
st.write(f"당신이 선택한 숫자는 {number}입니다.")
