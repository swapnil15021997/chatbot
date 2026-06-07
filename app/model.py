from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

class ChatModel:

    def __init__(self):

        self.tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-small")
        self.model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-small")

    def generate(self,chat_history_ids,user_input):
        new_input_ids = self.tokenizer.encode(user_input + self.tokenizer.eos_token, return_tensors='pt')
        
        if chat_history_ids is not None:   
            bot_input_ids = torch.cat([chat_history_ids, new_input_ids], dim=-1)
        else:
            bot_input_ids = new_input_ids

        
        chat_history_ids = self.model.generate(
            bot_input_ids,
            max_length=1000,
            pad_token_id=self.tokenizer.eos_token_id,

            # 🔥 IMPORTANT SETTINGS
            do_sample=True,
            temperature=0.7,
            top_k=50,
            top_p=0.95,

            no_repeat_ngram_size=3
        )

        response = self.tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)

        return chat_history_ids,response


chat_model = ChatModel()