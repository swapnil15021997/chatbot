# from transformers import AutoTokenizer, AutoModelForCausalLM
# import torch

# class ChatModel:

#     def __init__(self):

#         self.tokenizer = AutoTokenizer.from_pretrained("microsoft/DialoGPT-small")
#         self.model = AutoModelForCausalLM.from_pretrained("microsoft/DialoGPT-small")

#     def generate(self,chat_history_ids,user_input):
#         new_input_ids = self.tokenizer.encode(user_input + self.tokenizer.eos_token, return_tensors='pt')
        
#         if chat_history_ids is not None:   
#             bot_input_ids = torch.cat([chat_history_ids, new_input_ids], dim=-1)
#         else:
#             bot_input_ids = new_input_ids

        
#         chat_history_ids = self.model.generate(
#             bot_input_ids,
#             max_length=1000,
#             pad_token_id=self.tokenizer.eos_token_id,

#             # 🔥 IMPORTANT SETTINGS
#             do_sample=True,
#             temperature=0.7,
#             top_k=50,
#             top_p=0.95,

#             no_repeat_ngram_size=3
#         )

#         response = self.tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)

#         return chat_history_ids,response


# chat_model = ChatModel()

from transformers import BlenderbotTokenizer, BlenderbotForConditionalGeneration


class ChatModel:

    def __init__(self):
        model_name = "facebook/blenderbot-400M-distill"

        self.tokenizer = BlenderbotTokenizer.from_pretrained(model_name)
        self.model = BlenderbotForConditionalGeneration.from_pretrained(model_name)

    def generate(self, history, user_input):

        history = history or []

        conversation = "\n".join(history)

        prompt = f"""
{conversation}
User: {user_input}
Bot:
"""

        inputs = self.tokenizer(
            prompt,
            return_tensors="pt",
            truncation=True,
            max_length=512
        )

        output = self.model.generate(
            **inputs,
            max_length=100,
            do_sample=True,
            temperature=0.7,
            top_p=0.9
        )

        response = self.tokenizer.decode(
            output[0],
            skip_special_tokens=True
        )

        history.append(f"User: {user_input}")
        history.append(f"Bot: {response}")

        # keep last 10 messages
        history = history[-10:]

        return history, response


chat_model = ChatModel()