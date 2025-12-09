import constants
import yaml
# from huggingface_hub import hf_hub_download
# from transformers import AutoTokenizer, AutoModelForCausalLM, Pipeline
#from transformers import Pipeline

# Load Huggingface API key
CONFIG_FILE = constants.config

print("CONFIG_FILE:", CONFIG_FILE)

# Load the config file
with open(CONFIG_FILE, 'r') as config_file:
    config = yaml.safe_load(config_file, Loader=yaml.Loader)

HUGGINGFACE_API_KEY = config['HuggingFace']['key']