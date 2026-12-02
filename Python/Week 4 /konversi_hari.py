#!/usr/bin/env python
# coding: utf-8

# In[1]:


#membuat modul 
# fungsi konversi jam ke hari 
def hari(jam): 
    print(f"Konversi jam ke hari: {int(jam/24)}") 
    
# fungsi konversi jam ke menit 
def menit(jam): 
    print(f"Konversi jam ke menit: {jam*60}") 
    
# fungsi konversi jam ke detik 
def detik(jam): 
    print(f"Konversi jam ke detik: {jam*3600}")

