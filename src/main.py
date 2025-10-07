from fastapi import FastAPI
from pydantic import BaseModel
from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

app = FastAPI()

model_name = "facebook/opt-125m"  # lightweight, CPU-compatible

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

class PromptRequest(BaseModel):
    prompt: str
    max_tokens: int = 50
    temperature: float = 0.7

@app.post("/generate")
async def generate_text(request: PromptRequest):
    input_ids = tokenizer.encode(request.prompt, return_tensors="pt")
    output = model.generate(
        input_ids,
        max_new_tokens=request.max_tokens,
        temperature=request.temperature
    )
    result = tokenizer.decode(output[0], skip_special_tokens=True)
    return {"generated_text": result}
