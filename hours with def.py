while True:
    def computepay(h, r):
        return h * r
    hrs = input("Enter Hours (or q to quit):")
    rts = input("Enter Rate:")
    if hrs.lower() == "q":
        print("Goodbye")
        break
    try:
        h = float(hrs)
        r = float(rts)
        p = computepay(h, r)
        if 0 <= h <= 40:
            print("Pay", p)
        else:
            print("Pay", 40 * r + (h-40) * r * 1.5)
    except ValueError:
        print("Please try again!")