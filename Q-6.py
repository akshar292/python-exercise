# The parameter weekday is True if it is a weekday, and the parameter vacation is True if we are on vacation. We sleep in if it is not a weekday or we're on vacation. Return True if we sleep in.


weekday= input("Is it a weekday? (yes/no): ").strip().lower()
vacation = input("Are we on vacation? (yes/no): ").strip().lower()


weekday = True if weekday == "yes" else False
vacation = True if vacation == "yes" else False

def sleep_in(weekday, vacation):
    if not weekday or vacation:
        return True
    else:
        return False

print("Do we sleep in?", sleep_in(weekday, vacation))
