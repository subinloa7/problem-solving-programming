# 문제 6) 두 배송 상자에 물건 나누기 (Lv.4)
# 문제 : (1) N개의 물건 중 서로 다른 네 개를 선택하여 두 배송 상자에 정확히 두 개씩 담으시오. 
# (2) 각 상자에 담긴 물건의 무게 합은 상자의 허용 무게 W를 초과할 수 없음.
# 다음 우선순위에 따라 물건을 선택하고 배치하시오.
# 1. 두 상자에 담은 물건의 전체 무게를 최대화함. 
# 2. 전체 무게가 같다면 두 상자에 담긴 무게의 차이를 최소화함. 
# 무게가 같은 물건도 서로 다른 위치에 있으면 별개의 물건으로 취급함. 
# 예시 설명 : 가장 무거운 네 물건 3, 4, 5, 7의 전체 무게는 19임. 어느 두 물건을 같은 상자에 담느냐에 따라 무게 차이가 달라짐. 
# 첫 번째 상자 | 두 번째 상자 | 두 상자의 무게 차이 
# 3 + 4 = 7 | 5 + 7 = 12 | 5
# 3 + 5 = 8 | 4 + 7 = 11 | 3
# 3 + 7 = 10 | 4 + 5 = 9 | 1
# 구현 조건 : (1) i < j < k < l을 만족하는 네 물건의 조합을 중첩 반복문으로 탐색함. 
# (2) 각 조합에서 두 개씩 나누는 세 가지 방법을 확인함. 
# 입력 : (1) 첫 번째 줄에 물건 수 N과 상자 하나의 허용 무게 W가 주어짐. (4 <= N <= 40, 1 <= W <= 200)
# (2) 두 번째 줄에 N개의 물건 무게가 공백으로 구분되어 주어짐. (1 <= 각 무게 <= 100)
# 출력 : (1) 첫 번째 줄에 담을 수 있는 최대 전체 무게를 출력함. 
# (2) 두 번째 줄에 최대 전체 무게를 달성하는 배치 중 두 상자의 무게 차이의 최솟값을 출력함. 
# (3) 물건 네 개를 조건에 맞게 담을 수 없으면 -1만 출력함. 
# 입출력 예제 :
# 예제 입력 :
# 5 12 
# 2 3 4 5 7
# 예제 출력 :
# 19 
# 1

N, W = map(int, input().split())
weight = list(map(int, input().split()))

best_total = -1
best_gap = 0 

for i in range(N - 3):
  for j in range(i + 1, N - 2):
    for k in range(j + 1, N - 1):
      for l in range(k + 1, N):
        a, b, c, d = weight[i], weight[j], weight[k], weight[l]
        total = a + b + c + d

        arrangements = [[a + b, c + d], [a + c, b + d], [a + d, b + c]]

        for box1, box2 in arrangements:
          if box1 > W or box2 > W:
            continue

          gap = abs(box1 - box2)
          
          if total > best_total:
            best_total = total 
            best_gap = gap
          elif total == best_total and gap < best_gap:
            best_gap = gap 

print(best_total)
if best_total != -1:
  print(best_gap)
