import constants
import yaml
from huggingface_hub import hf_hub_download
# from transformers import AutoTokenizer, AutoModelForCausalLM, Pipeline

# Load Huggingface API key
CONFIG_FILE = constants.config

# Load the config file
with open(CONFIG_FILE, 'r') as config_file:
    config = yaml.safe_load(config_file, Loader=yaml.Loader)

#Set HuggingFace API Key
HUGGINGFACE_API_KEY = config['HuggingFace']['key']

#Model ID for llamba-3.2-1b on Hugging Face
huggingface_model = "TinyLlama/TinyLlama-1.1B-Chat-v1.0" # Replace with the actual model repo

# List of required files for the model
required_files = [
    "special_tokens_map.json",
    "generation_config.json",
    "tokenizer_config.json",
    "model.safetensors",
    "eval_results.json",
    "tokenizer.model",
    "tokenizer.json",
    "config.json"
]

# Download model files
for filename in required_files:
    download_location = hf_hub_download(
        repo_id=huggingface_model,
        filename=filename,
        token=HUGGINGFACE_API_KEY
    )
    print(f"File downloaded to: {download_location}")

#Load the tokenizer and model
model = AutoModelForCausalLM.from_pretrained(huggingface_model) # Enable trust_remote_code for safetensors
tokenizer = AutoTokenizer.from_pretrained(huggingface_model)

# Create a pipeline for text generation
text_generator = Pipeline(
    "text-generation",
    model=model,
    tokenizer=tokenizer,
    max_length=1000
)

# Example query
response = text_generator("What is the capital of France?")
print(response)