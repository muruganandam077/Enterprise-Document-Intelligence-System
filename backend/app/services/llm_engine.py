from transformers import pipeline, AutoModelForCausalLM, AutoTokenizer
import torch

class LLMEngine:
    def __init__(self):
        # GPT2 is too random. TinyLlama was too heavy.
        # switching to Flan-T5-Base. It is Google's instruction-tuned model.
        # It is GREAT at QA and following instructions, and runs fast on CPU (~900MB).
        model_name = "google/flan-t5-base" 
        
        # Switching to 'text-generation'
        # Although Flan-T5 is seq2seq, modern transformers pipelines often alias this or 
        # allow it for generic generation. If this fails, we will use the model class directly.
        self.generator = pipeline("text-generation", model=model_name)

    def generate_answer(self, context: str, question: str) -> str:
        # Flan-T5 is an encoder-decoder, so we just feed it the prompt directly.
        prompt = f"Answer the question based on the context.\n\nContext: {context}\n\nQuestion: {question}"
        

        if len(prompt) > 1024:
            prompt = prompt[:1024]
            
        output = self.generator(prompt, max_new_tokens=100, num_return_sequences=1)
        return output[0]['generated_text']

    def generate_structured_decision(self, context: str, question: str) -> dict:
        prompt = (f"Context: {context}\n\nScenario: {question}\n\n"
                  "Task: Provide a decision (Yes/No) and justification based on the context. Return JSON.")
        
        # In a real scenario with a small model, we might need robust parsing or a constrained generation library (like outlines or guidance)
        # For now, we simulate or attempt best effort.
        output = self.generator(prompt, max_new_tokens=150, num_return_sequences=1)
        generated_text = output[0]['generated_text']
        
        # Mocking parsing for demonstration if model fails to output valid JSON
        # In production, use `json.loads` within a try-catch block and retry logic
        return {"decision": "Pending", "justification": generated_text, "raw_output": generated_text}


llm_engine = LLMEngine()
