import math

numerator = int(input())
denominator = int(input())

def simplify(num,den):
    output = ""
    numerator = num
    denominator = den
    if numerator == 0:
        output += "0"
        return output
    
    elif numerator >= denominator:
        output = output + str(int(numerator/denominator))
        numerator %= denominator

    if numerator > 0:
        gcf = int(math.gcd(numerator,denominator))
        numerator /= gcf
        denominator /= gcf
        if len(output) > 0:
            output += " "
        output += str(int(numerator)) + "/" + str(int(denominator))
    return output


print(simplify(numerator,denominator))