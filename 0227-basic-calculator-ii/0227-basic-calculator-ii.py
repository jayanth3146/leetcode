class Solution:
    def calculate(self, s: str) -> int:
        if not s:
            return 0

        current_sum = 0
        last_number = 0
        total_number = 0
        operator ="+"

        for i,char in enumerate(s):
            # form the multi digit number
            if char.isdigit():
                current_sum = current_sum * 10 + int(char)

            #if character is a operator or if we need to check if we reahed end of the string
            if (not char.isdigit() and char != " ") or i == len(s)-1:
                if operator == "+":
                    total_number+=last_number
                    last_number = current_sum
                elif operator == "-":
                    total_number+=last_number
                    last_number = -current_sum
                elif operator == "*":
                    last_number = last_number * current_sum
                elif operator == "/":
                    # python-specific integer division truncation toward zero
                    last_number = int(last_number / current_sum)

                operator =char
                current_sum = 0
        total_number+=last_number
        return total_number        