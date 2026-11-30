currency=input("Please enter the country you are going to: ").upper()
if currency=="USA":
    print("The currency of USA is USD")
elif currency=="INDIA":
    print("The currency of India is INR")
elif currency=="JAPAN":
    print("The currency of Japan is JPY")
elif currency=="UK":
    print("The currency of UK is GBP")
elif currency=="EUROPE":
    print("The currency of Europe is EUR")
elif currency=="CANADA":
    print("The currency of Canada is CAD")
elif currency=="AUSTRALIA":
    print("The currency of Australia is AUD")
else:
    print("Sorry, we do not have information about the currency of that country.")