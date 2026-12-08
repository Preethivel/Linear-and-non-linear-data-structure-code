class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        best_year = 0
        best_count = 0

        for year in range(1950, 2051):      
            count = 0
            for birth, death in logs:     
                if birth <= year < death:  
                    count += 1
            if count > best_count:          
                best_count = count
                best_year = year

        return best_year
        