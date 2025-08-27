import chainlit as cl

@cl.on_chat_start
async def start():
    await cl.Message(content="�� Medical Chatbot is running! Ask me anything about health.").send()

@cl.on_message
async def main(message: cl.Message):
    response = f"✅ I received: '{message.content}'\n\nThis is a test response. The full system should work now!"
    await cl.Message(content=response).send()

if __name__ == "__main__":
    print("Simple chatbot ready!")
