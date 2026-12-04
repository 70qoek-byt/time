# 출퇴근 기록 웹앱

출근/퇴근 기록, 주별 대시보드, 월별 합계, 초과근무 계산, CSV 내보내기를 지원하는 웹앱입니다.
Streamlit으로 감싸서 배포합니다. 기록은 사용하는 브라우저(localStorage)에 저장됩니다.

## 파일 구성
- `app.py` : Streamlit 실행 파일
- `attendance.html` : 실제 화면과 기능
- `requirements.txt` : 필요한 패키지
- `.gitignore` : 깃허브에 올리지 않을 파일 목록

## 로컬 실행
```
pip install -r requirements.txt
streamlit run app.py
```

## 배포 (Streamlit Community Cloud)
1. 이 폴더의 파일을 GitHub 저장소에 올립니다.
2. https://share.streamlit.io 에서 저장소를 선택하고 Main file path를 `app.py`로 지정합니다.
