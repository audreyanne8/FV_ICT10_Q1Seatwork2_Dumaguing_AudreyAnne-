from pyscript import document, display

def generate_order(event): 
    # having this event (i used this in drill 2) helps avoid duplicates
    document.querySelector("#output").innerHTML = ""
    
    # this helps get the input values 
    name = document.querySelector("#name").value
    address = document.querySelector("#address").value
    number = document.querySelector("#number").value
    
    # this checks if the customer filled up all the fields
    if not name or not address or not number:
        display("Please fill in all fields!", target="output")
        return
    

#having the total will help add the values together and reflect in the f string
    total = 0
    items_text = ""
    
    if document.querySelector("#top1").checked:
        items_text += "𐙚 Draped Sleeve Top: ₱1500\n"
        total += 1500
    
    if document.querySelector("#top2").checked:
        items_text += "𐙚 Satin Top: ₱1500\n"
        total += 1500
        
    if document.querySelector("#top3").checked:
        items_text += "𐙚 Halter Top: ₱2500\n"
        total += 2500

    profile = f"""⋆. 𐙚 ˚ Your Order ˚ 𐙚 .⋆

Customer Details:
Name: {name}
Address: {address}
Phone: {number}

Items Ordered:
{items_text} 
Total Amount: ₱{total}

Thank you for your order! 𐙚 """
    
    # Display the order summary
    display(profile, target="output")