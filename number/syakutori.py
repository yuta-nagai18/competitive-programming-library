N=int(input())

ans=0
tmp=0
right=0

for left in range(N):
    while right<N and """(rightを1個進めたときに満たす必要のある条件)""":
        # 条件を進める
        # tmp=f(right)
        right+=1

    # 答えを更新
    # ans=f(left,right) 

    if right==left:
        right+=1
    else:
        # 条件を戻す
        # tmp=f(left)

# 〇問題を解くステップ
# 　➀条件がどちらの構造に当てはまるか
# 　　(i) 含まれる区間も条件を満たす：条件を満たす右端の最大値を探す
# 　　　whileで、条件を満たす間は進み続ける 
# 　　　例 ) 総和がx以下 (tmp+a[right]≤x)
# 　　(ii) 含む区間も条件を満たす：条件を満たす右端の最小値を探す
# 　　　whileで、条件を満たさない間は進み続ける
# 　　　例) 総和がx以上 tmp<x  ※ (ii)ではwhile節の後にif tmp<x:breakも         

# 　➁見つけた右端を使って目的の値を計算する
# 　　(i) 個数: ans += right - left
# 　　　　最大長: ans = max(ans, right - left)
# 　　(ii) 個数: ans += N - right + 1
# 　　　　最小長: ans = min(ans, right - left)