import mesop as me
from apps import gemini_chat

@me.page(path="/")
def main():
    me.text("Mesop App Catalog", type="headline-4")
    me.markdown("""
        Welcome to the Mesop App Catalog.

        This is a collection of sample applications built with Mesop.
    """)
    with me.box(style=me.Style(display="flex", flex_direction="row", gap=16)):
        me.card(
            title="Gemini Chat",
            content=me.markdown("A simple chatbot powered by Gemini 2.5 Pro."),
            style=me.Style(width=300),
            on_click=lambda e: me.navigate("/gemini_chat"),
        )
