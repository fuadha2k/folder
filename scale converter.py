scale=(input("Enter the scale you want to convert from (cm/Foot/Inch): ")).upper()
if scale=="CM":
    cm=float(input("Enter the length in centimeters: "))
    foot=cm/30.48
    inch=cm/2.54
    print(f"{cm} cm is equal to {foot} feet and {inch} inches")
elif scale=="FOOT":
    foot=float(input("Enter the length in feet: "))
    cm=foot*30.48
    inch=foot*12
    print(f"{foot} feet is equal to {cm} cm and {inch} inches")
elif scale=="INCH":
    inch=float(input("Enter the length in inches: "))
    cm=inch*2.54