import streamlit as st
import random

# 1. 기본 데이터 설정
agreements = ['람사르 협약', '몬트리올 의정서', '런던 협약', '교토 의정서', '바젤 협약', '파리 협정']
country = ['이란', '캐나다', '영국', '일본', '스위스', '프랑스']
total_questions = len(agreements)

# 2. 세션 상태(session_state) 초기화
if 'initialized' not in st.session_state:
    b = list(range(total_questions))
    random.shuffle(b)
    st.session_state.b = b            # 섞인 문제 인덱스 배열
    st.session_state.current_idx = 0  # 현재 풀고 있는 문제 번호 (0부터 시작)
    st.session_state.score = 0        # 현재 점수
    st.session_state.quiz_over = False # 퀴즈 종료 여부
    st.session_state.last_answer_status = None # 이전 문제 정답 여부 저장용
    st.session_state.initialized = True

# 앱 타이틀 및 소개
st.title("🌍 국제 환경 협약 맞추기 퀴즈")
st.write("제시되는 환경 협약에 관련된 국가의 이름을 맞춰보세요!")
st.divider()

# 3. 게임 진행 중일 때
if not st.session_state.quiz_over:
    current_q_num = st.session_state.current_idx
    actual_item_idx = st.session_state.b[current_q_num]
    
    # 진행 상황 표시 (예: 문제 1 / 6)
    st.subheader(f"문제 {current_q_num + 1} / {total_questions}")
    
    # 정답 입력 폼
    with st.form(key='quiz_form', clear_on_submit=True):
        user_answer = st.text_input(
            f"**'{agreements[actual_item_idx]}'**에 관련된 국가의 이름은?:",
            placeholder="국가 이름을 입력하세요 (예: 대한민국)"
        )
        submit_button = st.form_submit_button(label='정답 제출')
        
    if submit_button:
        # 정답 확인 (공백 제거)
        correct_answer = country[actual_item_idx]
        if user_answer.strip() == correct_answer:
            st.session_state.score += 1
            st.session_state.last_answer_status = ("success", "🎉 정답입니다!")
        else:
            st.session_state.last_answer_status = ("error", f"❌ 오답입니다! (정답은 **{correct_answer}** 입니다.)")
            
        # 다음 문제로 넘어가기 위한 인덱스 증가
        st.session_state.current_idx += 1
        
        # 모든 문제를 다 풀었는지 확인
        if st.session_state.current_idx >= total_questions:
            st.session_state.quiz_over = True
            
        st.rerun()

    # 바로 이전 문제의 채점 결과가 있다면 화면에 표시
    if st.session_state.last_answer_status:
        status_type, msg = st.session_state.last_answer_status
        if status_type == "success":
            st.success(msg)
        else:
            st.error(msg)

# 4. 게임이 끝났을 때 결과 화면
else:
    # 마지막 문제의 정답/오답 결과도 마저 보여주기
    if st.session_state.last_answer_status:
        status_type, msg = st.session_state.last_answer_status
        if status_type == "success":
            st.success(msg)
        else:
            st.error(msg)
            
    st.divider()
    st.success("🏁 모든 문제를 푸셨습니다! 고생하셨습니다.")
    
    final_score = st.session_state.score
    st.metric(label="최종 점수", value=f"{final_score} / {total_questions}")
    
    # 점수별 피드백 메시지
    if final_score == total_questions:
        st.balloons() # 만점일 때만 축하 풍선!
        st.markdown("### 🏆 **만점입니다! 환경 협약 박사시군요!**")
    elif final_score >= 4:
        st.markdown("### 👍 **조금만 더 노력해봅시다! 좋은 성적이에요.**")
    else:
        st.markdown("### 📖 **다시 공부해보세요. 할 수 있습니다!**")
        
    # 다시 시작하기 버튼
    if st.button("🔄 퀴즈 다시 도전하기"):
        # 세션 상태 초기화하여 처음부터 시작하도록 함
        del st.session_state.initialized
        st.rerun()
        