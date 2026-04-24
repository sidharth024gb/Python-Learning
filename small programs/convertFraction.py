import sys

def convertFraction():
    
    if not(len(sys.argv) == 5 or len(sys.argv) == 4):
        print("Usage: python convertFraction.py toImproper <whole> <numerator> <denominator>")
        print("Usage: python convertFraction.py toMixed <numerator> <denominator>")
        return

    try:
        operation = sys.argv[1]

        # Sample usage: 
        # To convert 9 1/9:
        # python convertFraction.py toImproper 9 1 9
        if (operation == "toImproper"):
            whole = int(sys.argv[2])
            num = int(sys.argv[3])
            den = int(sys.argv[4])

            if den == 0:
                print("Error: Denominator cannot be zero.")
                return

            # Core logic: (Whole * Denom) + Numerator
            new_numerator = (whole * den) + num
            
            print(f"Result: {new_numerator}/{den}")

        # Sample usage: 
        # To convert 82/9:
        # python convertFraction.py toMixed 82 9
        if (operation == "toMixed"):
            num = int(sys.argv[2])
            den = int(sys.argv[3])

            if den == 0:
                print("Error: Denominator cannot be zero.")
                return

            whole = int(num/den)
            new_numerator = num % den

            print(f"Result: {whole} {new_numerator}/{den}")
    except ValueError:
        print("Error: All arguments must be integers.")

if __name__ == "__main__":
    convertFraction()
