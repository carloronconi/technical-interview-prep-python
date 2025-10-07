from typing import List


def coin_change(coins: List[int], amount: int) -> int:
    """
    Dynamic programming solution to the classic 'Coin Change' problem.
    Returns the minimum number of coins needed to make up the given amount.
    If not possible, returns -1.
    """
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)

    return dp[amount] if dp[amount] != float("inf") else -1
