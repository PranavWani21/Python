class NotEligibleToVote(Exception):
    def __init__(self,msg='not eligible to vote'):
        self.__msg=msg
    def __str__(self):
        return self.__msg

try:
    age=int(input("age:"))
    if age<18:
        raise NotEligibleToVote("!! NOT ELIGIBLE !!")

except ValueError as e:
    print("Caught Exception: You must enter a number, not a string!")
    print(e)

except NotEligibleToVote as e:
    print(e)
