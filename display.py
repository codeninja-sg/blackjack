# Function to print the cards
def display_cards(cards):
  s = ""
  for card in cards:
    s = s + "\t ________________"
  print(s)
 
  s = ""
  for card in cards:
    s = s + "\t|                |" 
  print(s)
 
  s = ""
  for card in cards:
    if card.facedown:
      s = s + "\t|  ?             |"  
    else:
      if card.rank == '10':
        s = s + "\t|  {}            |".format(card.rank)
      else:
        s = s + "\t|  {}             |".format(card.rank)
  print(s)
 
  s = ""
  for card in cards:
      s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    if card.facedown:
      s = s + "\t|       ?        |"
    else:
      s = s + "\t|       {}        |".format(card.suit)
  print(s)    
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)
 
  s = ""
  for card in cards:
    s = s + "\t|                |"
  print(s)    
 
  s = ""
  for card in cards:
    if card.facedown:
      s = s + "\t|             ?  |"  
    else:
      if card.rank == '10':
        s = s + "\t|            {}  |".format(card.rank)
      else:
        s = s + "\t|            {}   |".format(card.rank)
  print(s)
         
  s = ""
  for card in cards:
    s = s + "\t|________________|"
  print(s)        
 
  print()
