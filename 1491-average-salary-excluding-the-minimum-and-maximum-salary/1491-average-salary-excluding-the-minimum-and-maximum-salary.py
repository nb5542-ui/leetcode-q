class Solution(object):
    def average(self, salary):
        total = 0
        salary.sort()

        for i in range(1,len(salary)-1):

            total += salary[i]

        return float(total)/(len(salary)-2)

        