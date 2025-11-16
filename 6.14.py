facebook = False
twitter = False
instagram = False

answers = input ("Which account do you have? (facebook, twitter, instagram): ")

if "facebook" in answers:
    facebook = True
if "twitter" in answers:
    twitter = True
if "instagram" in answers:
    instagram = True

two_acc = (facebook + twitter + instagram)

if two_acc >= 2:
    print("You are a good influencer!")
else:
    print("You need to work on your social media.")
    
    


