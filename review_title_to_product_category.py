#!/usr/bin/env python
# coding: utf-8

# In[1]:


get_ipython().run_line_magic('pip', 'install langchain-ollama pandas')


# In[2]:


from langchain_ollama import ChatOllama


# In[3]:


llm = ChatOllama(model="llama3")


# In[4]:


import pandas as pd


# In[5]:


df = pd.read_csv("Fashion_rating_2.csv")


# In[6]:


df = df[["product_name"]]


# In[7]:


df.head()


# In[8]:


def classify_product(text):
    if pd.isna(text) or str(text).strip() == "":
        return None
        
    prompt = f"""
    Classify the product based on the product name: "{text}".

    Step 1: Choose ONE product type:
    Clothing, Footwear, Accessories, Jewelry, Eyewear, Cosmetics, Other.

    Step 2: Choose ONE usage type:
    Casual, Home, Formal, Office, Sport, Kids, Luxury.

    Return ONLY a 2-word category in this format:
    [Usage] [Product]

    Examples:
    Casual Clothing
    Formal Footwear
    Luxury Jewelry
    Casual Eyewear
    Casual Cosmetics

    Do NOT explain. Return ONLY the category.
    """

    ai_msg = llm.invoke(prompt)
    category = ai_msg.content.strip()

    return category


# In[9]:


df_small = df.head(10).copy()
df_small["product_category"] = df_small["product_name"].apply(classify_product)


# In[10]:


df_small[["product_name", "product_category"]]


# In[11]:


unique_names = df["product_name"].dropna().unique()

print(f"Total rows: {len(df)}")
print(f"Unique product names: {len(unique_names)}")


# In[12]:


mapping = {}

for name in unique_names:
    try:
        mapping[name] = classify_product(name)
    except:
        mapping[name] = "Other"


# In[13]:


df["product_category"] = df["product_name"].map(mapping)


# In[14]:


df[["product_name", "product_category"]].head(10)


# In[15]:


df["product_category"].value_counts()


# In[ ]:


df.to_csv("products_with_category.csv", index=False)

