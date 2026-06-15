"""
เขียบนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number rang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""


class Solution:

    def number_to_thai(self, number: int) -> str:
        result = ""
        leftover = number
        indexLoop = 0
        thaiMap = {
            1:"หนี่ง",
            2:"สอง",
            3:"สาม",
            4:"สี่",
            5:"ห้่า",
            6:"หก",
            7:"เจ็ด",
            8:"แปด",
            9:"เก้า",
            10:"สิบ"
        }
        thaiDigit = ["","ล้าน","แสน","หมื่น","พัน","ร้อย","สิบ",""]
        
        if number < 0:
            return "number can not less than 0"
        elif number == 0:
            return "ศูนย์"
        elif number == 1:
            return "หนี่ง"
        elif number <=10:
            return thaiMap.get(number)

        while leftover > 10:
            lastDigit = leftover%10
            if thaiMap.get(lastDigit):
                if lastDigit==1 and indexLoop==0:
                    result = thaiDigit.pop()+"เอ็ด"+result
                else:
                    result = thaiMap.get(lastDigit)+thaiDigit.pop()+result
            else:
                thaiDigit.pop()
            leftover= leftover//10
            indexLoop += 1
            # print(result)
        # return result
        return thaiMap.get(leftover)+thaiDigit.pop()+result
    