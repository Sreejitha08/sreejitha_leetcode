class Cashier:

    def __init__(self, n: int, d: int, pro: list[int], pri: list[int]):
        self.n=n
        self.d=d
        self.c=0
        self.dic={}
        for i in range(len(pro)):
            self.dic[pro[i]]=pri[i]
    def getBill(self, pro: list[int], amount: list[int]) -> float:
        cost=0
        for i in range(len(pro)):
            cost+=(self.dic[pro[i]]*amount[i])
        self.c+=1
        if self.c%self.n==0:
            cost=cost*(100-self.d)/100
        return cost
# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)