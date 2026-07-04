# our goal is to make the maximum profit 

#we will purchase the stock when it is lowest value and sell it when it is in its highest value to make maximum profit 

prices = [7,1,5,3,6,4]
def maxProfit(prices):
    minn = prices[0]
    profit = 0 
    for i in range(len(prices)):
        cost = prices[i]-minn
        profit = max(profit,cost)
        minn = min(minn, prices[i])
    return profit

print(maxProfit(prices))
#TC: O(n) where n is the length of the prices array
#SC: O(1) as we are using constant space