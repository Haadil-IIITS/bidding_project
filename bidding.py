
import art
print(art.logo)
bid=dict()
choose='y'
while choose=='y':

        name=str(input("enter name :"))
        price=int(input("enter price :"))
        bid[name]=price
        choose=str(input("anyone wants to bid :(y,n)"))
        print("\n"*200)

print(bid)
highest_bid=max(bid.values())
bidname=max(bid,key=bid.get)
print(f"highest bid is of {highest_bid} by {bidname} ")

