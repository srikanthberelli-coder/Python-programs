def get_phone(country,area,first,last):
  return f"   -{area}-      {country}-{first}-{last}"
phone_num = get_phone(area=507209,country="+91",last=24201,first=95427) 

"""here i didn't follow any 
order because i'm using keyword argument
"""
print(phone_num)