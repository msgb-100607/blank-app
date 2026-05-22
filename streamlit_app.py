import streamlit as st

# 타이틀부터 이거 완전 파티네 👆🤓👆
st.title("📦 원진원의 배송비 안내 프로그램")
st.subheader("야말~~ 이거 진짜에요~? 배송비 알려준다 이말이야.")

st.divider()

# 1. 정기 회원 여부 (공주동아리 가입했냐?)
member = st.radio(
    "너 정기 회원(공주동아리) 맞냐?",
    ('y', 'n'),
    captions = ["응, 나 대장공주 회원이야 ☝️", "아니... 나 일반 회원인데..."]
)

# 2. 주문 금액 입력
total = st.number_input('주문 금액 얼마인지 바로 한번 땡➡️겨 보겠습니다 (원):', min_value=0, value=0, step=1000)

st.divider()

# 3. 버튼 누르면 정산 드간다
if st.button('야말~~ 총 결제금액 확인하기'):
    if member == 'y':
        st.success('정기회원으로 배송비가 면제된다 이말이야! 이거 완전 파티네 👆🤓👆')
    else:
        st.error('이거 ㅈ@됐네... 배송비 3천원이 부과된다 이말이야.')
        total = total + 3000
        
    # 결과 보여주기 (ㅇㄱㅈㅉㅇㅇ?)
    st.metric(label="니가 최종적으로 내야 할 돈", value=f"{total:,} 원")
    st.info(f'뭐에요 이거..? 결론은 총금액 {total:,}원이다 이말이야.')
