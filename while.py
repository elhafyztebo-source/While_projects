#-----------------------------------------------------------------------
#-- Loop => While Training--
#--Simple Passworld Guess--
#-------------------------------------------------------------------------

tries = 3

mainpassword = "Tebo@123"

inputpassword = input("Enter Your Password: ")

while inputpassword != mainpassword:
       tries -= 1 # tries = tries -1
       inputpassword = input("Enter Your Password: ")

       print(f"worng password {'Last' if tries == 0 else tries} Chance Left")

       inputpassword = input("Enter Your Password: ")

       print("All tries his finiched.")

       if tries == 0 :
        
        break 
   