# MODULES AND PIP :MODULE GIVE PREDEFINE FUNCATIONS TO USE OR PIP IS USED TO INDSTALL THE MODULE IN OUR CODE 
#MODULES IN PYTHON ARE TWO TYPE : EXTERNSL AND INTERNAL 
import requests
import math # Math is internal module here 
print(math.sqrt(56))
import os 
r = requests.get("https://www.google.com")
print(r.text)
 
import hl_module
print(hl_module.hellow_world("jupiter"))