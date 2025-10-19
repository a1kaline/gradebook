#-------------------------------------------
# gardebook/utils.py
#-------------------------------------------

"""성적 계산관련 유틸리티 함수"""

def mean(scores):
    """리스트의 평균을 계산"""
    if not scores:
        return 0.0
    return sum(scores) / len(scores)

def letter_grade(avg):
    """평균(avg)을 받아 학점 문자 반환"""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


