# 문제 6) 버블 정렬과 선택 정렬의 실행 시간 비교하기 (Lv.3)
# 문제 : (1) 동일한 데이터를 버블 정렬과 선택 정렬로 각각 오름차순 정렬하고, 정렬에 걸린 실행 시간을 비교하시오.
# (2) bubble_sort(numbers)와 selection_sort(numbers) 두 함수를 작성하시오.
# (3) 두 함수는 전달받은 리스트를 직접 수정하여 정렬함.
# 데이터 생성 : (1) 원소 수 N을 입력받고 random.seed(42)를 사용함.
# (2) original = []로 시작하여 반복문에서 original.append(random.randint(0, 10000))을 N번 실행해 원본 리스트를 생성함.
# (3) import random을 사용함. 
# 시간 측정 방법 : (1) time.perf_counter()의 정렬 직전, 직후 차이로 시간을 계산함.
# (2) 아래 기본 코드를 두 정렬 함수 정의와 original 리스트 생선 코드 다음에 배치하시오.
# import time 
# # bubble_sort(), selection_sort()와 original 리스트를 먼저 작성하세요.
# # 정렬 함수는 전달받은 리스트를 직접 수정합니다.
# for label, sort_function in [
#     ("BUBBLE", bubble_sort),
#     ("SELECTION", selection_sort),
# ]:
#     total_elapsed = 0.0
#
#     for trial in range(5):
#         numbers = original.copy() # 복사는 측정 전에 수행 
#
#         start = time.perf_counter()
#         sort_function(numbers)
#         end = time.perf_counter()
#
#         elapsed = end - start
#         total_elapsed += elapsed
#
#     average_elapsed = total_elapsed / 5
#     print(f"{label} {average_elapsed:.6f}")
# 구현 조건 : (1) 버블 정렬은 한 바퀴마다 비교 범위를 줄이고, 교환이 없으면 조기 종료함.
# (2) 선택 정렬은 남은 구간의 최솟값을 찾고, 필요한 경우에만 교환함.
# (3) 각 정렬을 5회씩 측정하고 평균 실행 시간을 계산함.
# (4) 매회 원본 리스트를 새로 복사하여 사용함.
# (5) 데이터 생성, 리스트 복사, 결과 출력은 측정 시간에 포함하지 않음.
# (6) 정렬 함수 안에서 print()를 사용하지 않음.
# (7) sort(), sorted(), mim(), max()를 사용하지 않음.
# 제출 안내 : (1) 두 정렬 함수와 시간 측정 코드를 제출함.
# (2) N = 500, 1000, 2000에서 측정한 평균 실행 시간 표를 제출 코드 하단에 # 주석으로 작성함.
# (3) 다음 세 질문에 대한 짧은 답변도 코드 하단에 # 주석으로 작성함. 주석은 실행 결과에 출력하지 않음.
# (4) 원소가 증가하면 실행 시간은 어떻게 달라지는가?
# (5) 두 정렬 모두 0(N의 제곱) 인데도 실행 시간이 다른 이유는 무엇인가?
# (6) 한 번의 측정 결과만으로 어느 정렬이 항상 빠르다고 결론 내릴 수 있는가?
# 채점 안내 : (1) 실행 시간은 환경과 측정 시점에 따라 달라지므로 예시 숫자와 비교하지 않음.
# (2) 자동 채점은 정상 실행과 두 줄의 출력 형식만 확인함. 
# (3) 정렬 알고리즘, 측정 방법, 측정표와 답변은 관리자가 제출 코드를 확인함. 
# (4) 테스트별 제한은 컨테이너 시작 시간을 포함하여 60초임.
# (5) 실행 버튼은 일반 실행 제한 6초가 적용되므로 큰 N의 검증은 문제 채점으로 진행함.
# 입력 : 원소 수 N이 주어짐. (100 <= N <= 3,000)
# 출력 : (1) 첫 번째 줄에 BUBBLE 평균 시간을 출력함.
# (2) 두 번째 줄에 SELECTION 평균 시간을 출력함.
# (3) 평균 시간은 초 단위로 소수점 아래 6자리까지 출력함. 예 : print(f"BUBBLE {average:.6f}").
# (4) 아래 예시는 출력 형식이며, 숫자는 정답 기준이 아님.
# 입출력 예제 :
# 예제 입력 :
# 1000
# 예제 출력 :
# BUBBLE 0.045123
# SELECTION 0.018456

import random
import time

def bubble_sort(numbers):
    for end in range(len(numbers) - 1, 0, -1):
        swapped = False

        for i in range(end):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                swapped = True

        if not swapped:
            break

def selection_sort(numbers):
    for i in range(len(numbers) - 1):
        min_index = i

        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_index]:
                min_index = j

        if min_index != i:
            numbers[i], numbers[min_index] = numbers[min_index], numbers[i]

n = int(input())
random.seed(42)

original = []

for i in range(n):
    original.append(random.randint(0, 10000))

for label, sort_function in [
    ("BUBBLE", bubble_sort),
    ("SELECTION", selection_sort),
]:
    total_elapsed = 0.0

    for trial in range(5):
        numbers = original.copy()

        start = time.perf_counter()
        sort_function(numbers)
        end = time.perf_counter()

        elapsed = end - start
        total_elapsed += elapsed

    average_elapsed = total_elapsed / 5
    print(f"{label} {average_elapsed:.6f}")
