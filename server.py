from vllm import LLM, SamplingParams
from flask import Flask, request, jsonify
import torch

app = Flask(__name__)

llm = LLM(
   model="meta-llama/Llama-3.2-3B-Instruct",
   tensor_parallel_size=1,
   gpu_memory_utilization=0.8,
   trust_remote_code=True,
   dtype=torch.float16,
)

sampling_params = SamplingParams(
   temperature=0.7,
   top_p=0.9,
   max_tokens=512,
   stop=["<|eot_id|>"]
)

def format_prompt(user_message):
   return f"<|begin_of_text|><|start_header_id|>user<|end_header_id|>\n\n{user_message}<|eot_id|><|start_header_id|>assistant<|end_header_id|>\n\n"

@app.route('/generate', methods=['POST'])
def generate():
   data = request.json
   prompt = data.get('prompt', '')
   formatted_prompt = format_prompt(prompt)
   outputs = llm.generate([formatted_prompt], sampling_params)
   response = outputs[0].outputs[0].text.strip()
   return jsonify({'response': response})

@app.route('/health', methods=['GET'])
def health():
   return jsonify({'status': 'healthy'})

if __name__ == '__main__':
   app.run(host='0.0.0.0', port=8000)