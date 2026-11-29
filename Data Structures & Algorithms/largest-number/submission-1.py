class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        #We get the biggest first digit
        #Tie breaker, if the other digits are greater than the biggest matching first digits (or else itll make the next digits smaller).
        #We cant compare characters incase the numbers dont match in length. and value definitely not. So, we can make both numbers big enough so the comparison stops at te longest numbers last value, since thats how we want to compare. think, 3->30. but if we compare then it'll make 30 go since we do ascending value and 0 is greater than  None . but if we repeat the v alues how we would if they werre cnsecutive and comare, we cna see which is truly greater. like 33 vs 30 (see! the two threes together is better than keeping the 30, whih is also ebcause we have the matching numebrs actually show us the difference) even with longer numbers like 31 vs 31143, we can see that 31 is betterwhen it repeats its grreater tan 311, at 313 , and the number where they disagree in size (as we will see), it will repeat and show which value is greayert
        nums = list(map(str,nums))
        nums.sort(key = lambda num: (num[0], num * 100), reverse = True)
        output = "".join(nums)
        return output if output[0] != "0" else "0"