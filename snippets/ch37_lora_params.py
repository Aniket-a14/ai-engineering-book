import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, TaskType, get_peft_model

torch.manual_seed(7)
name = "HuggingFaceTB/SmolLM2-135M-Instruct"
tokenizer = AutoTokenizer.from_pretrained(name)
tokenizer.pad_token = tokenizer.eos_token
model = AutoModelForCausalLM.from_pretrained(name)
model = get_peft_model(model, LoraConfig(task_type=TaskType.CAUSAL_LM, r=4,
    lora_alpha=8, target_modules=["q_proj", "v_proj"]))
train = ["Q: double charge? A: billing", "Q: parcel late? A: delivery",
         "Q: cancel order? A: refund"]
valid = ["Q: invoice charged twice? A: billing", "Q: shipment delayed? A: delivery"]
def batch(texts):
    x = tokenizer(texts, return_tensors="pt", padding=True)
    x["labels"] = x["input_ids"].clone().masked_fill(x["attention_mask"] == 0, -100)
    return x
v = batch(valid); model.eval()
with torch.no_grad(): before = model(**v).loss.item()
opt = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=1e-3)
for _ in range(3):
    model.train(); opt.zero_grad(); loss = model(**batch(train)).loss
    loss.backward(); opt.step(); model.eval()
with torch.no_grad(): after = model(**v).loss.item()
model.save_pretrained("build/ch37-adapter")
print("adapter saved:", True)
print("model: SmolLM2-135M-Instruct")
print("trainable parameters:", sum(p.numel() for p in model.parameters() if p.requires_grad))
print(f"held-out loss: {before:.3f} -> {after:.3f}")
