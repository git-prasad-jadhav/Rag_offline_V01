from llama_cpp import Llama

llm = Llama(model_path="models/mistral-7b-instruct.gguf", n_ctx=2048)

def generate_answer(context, question):
    prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"
    output = llm(prompt, stop=["\n"], echo=False, max_tokens=256)
    return output['choices'][0]['text'].strip()
