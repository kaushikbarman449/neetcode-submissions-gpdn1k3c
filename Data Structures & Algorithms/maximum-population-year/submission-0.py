class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        population = [0] * 101
        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1
        
        # prefixSum
        maxPopulation = 0
        currentPopulation = 0
        resultYear = 1950

        for i in range(101):
            currentPopulation += population[i]
            if currentPopulation > maxPopulation:
                maxPopulation = currentPopulation
                resultYear = i + 1950
        
        return resultYear