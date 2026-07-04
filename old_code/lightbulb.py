from gpiozero import LED

def lighton():
    red = LED(14)
    red.on()

def lightoff():
    red = LED(14)
    red.off()

def testprint():
    print("module works")