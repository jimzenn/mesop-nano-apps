import mesop as me
import mesop.labs as mel
import google.generativeai as genai

@me.page(path="/gemini_chat")
def app():
    me.text("Gemini 2.5 Pro Chat")

    if not me.state(State).genai_api_key:
        me.text("Enter your Gemini API key to get started:")
        me.input(label="API Key", on_input=on_api_key_input, password=True)
        return

    me.chat(transform)

def on_api_key_input(e: me.InputEvent):
    me.state(State).genai_api_key = e.value
    genai.configure(api_key=e.value, transport="rest")
    me.state(State).model = genai.GenerativeModel("gemini-2.5-pro")


def transform(input: str, history: list[mel.ChatMessage]):
    # Add the user's message to the history
    history.append(mel.ChatMessage(role="user", content=input))

    # Create a new list of messages for the API, without the Mesop-specific fields
    api_messages = [
        {"role": msg.role, "parts": [{"text": msg.content}]} for msg in history
    ]

    response = me.state(State).model.generate_content(api_messages)

    # Add the assistant's response to the history
    history.append(mel.ChatMessage(role="assistant", content=response.text))
    return response.text


@me.stateclass
class State:
    genai_api_key: str = ""
    model: genai.GenerativeModel
