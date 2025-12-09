import constants
import yaml
# from huggingface_hub import hf_hub_download
# from transformers import AutoTokenizer, AutoModelForCausalLM, Pipeline
#from transformers import Pipeline

# Load Huggingface API key


CONFIG_FILE = constants.config

import os
print("Current working directory:", os.getcwd())
print("Looking for file:", os.path.abspath(CONFIG_FILE))