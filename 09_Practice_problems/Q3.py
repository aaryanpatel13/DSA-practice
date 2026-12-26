#                               Best time to BUY and Sell Stock

def stock(prices):
    cp = prices[0]          # cost price
    max_profit = 0
    for i in range(len(1,prices)):
        profit = prices[i] - cp
        max_profit = max(profit,max_profit)
        cp = min(cp,prices[i])
        
    return max_profit
        