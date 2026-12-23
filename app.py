def withdraw(balances, account, amount, external_call):
    if type(amount) is not int or amount <= 0: raise ValueError("positive integer amount required")
    current=balances.get(account,0)
    if amount > current: raise ValueError("insufficient balance")
    updated={**balances,account:current-amount}
    external_call(account,amount)
    return updated
