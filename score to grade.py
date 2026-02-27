while True:
    scr = input("Enter Score (or 'q' to quit): ")
    
    if scr.lower() == 'q':
        print("Goodbye!")
        break
    
    try:
        fs = float(scr)
        
        if not 0 <= fs <= 1:
            print("Error, please enter within range of 0 to 1")
        elif fs >= 0.9:
            print("Grade: A")
        elif fs >= 0.8:
            print("Grade: B")
        elif fs >= 0.7:
            print("Grade: C")
        elif fs >= 0.6:
            print("Grade: D")
        else:
            print("Grade: F")
            
    except ValueError:
        print("Error, please enter within range of 0 to 1")