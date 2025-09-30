#!/usr/bin/env python
# coding: utf-8

# In[ ]:


get_ipython().run_cell_magic('writefile', 'models.py', 'from transformers import pipeline\n\nclass BaseModel:\n    def process(self, input_file):\n        raise NotImplementedError("Subclasses must override this method")\n\nclass TextToImageModel(BaseModel):\n    def __init__(self):\n        self._model_name = "runwayml/stable-diffusion-v1-5"\n        self.generator = pipeline("text-to-image", model=self._model_name)\n\n    def process(self, input_file):\n        with open(input_file, "r") as f:\n            text_prompt = f.read()\n        result = self.generator(text_prompt)\n        return f"Generated Image: {result}"\n\nclass ImageClassificationModel(BaseModel):\n    def __init__(self):\n        self._model_name = "google/vit-base-patch16-224"\n        self.classifier = pipeline("image-classification", model=self._model_name)\n\n    def process(self, input_file):\n        result = self.classifier(images=input_file)\n        return f"Classification Result: {result}"\n')

