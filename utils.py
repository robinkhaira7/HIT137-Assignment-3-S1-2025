#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'utils.py', 'import functools\n\ndef validate_input(func):\n    @functools.wraps(func)\n    def wrapper(*args, **kwargs):\n        if not args[1]:\n            raise ValueError("Input file is required!")\n        return func(*args, **kwargs)\n    return wrapper\n')

