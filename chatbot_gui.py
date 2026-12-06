"""Chatbot GUI — by Shabd Vyas. Built with Tkinter."""
import tkinter as tk

RESPONSES = {
    "hello": "Hello! How can I help you?",
    "hi": "Hi there!",
    "who are you": "I am a chatbot built by Shabd Vyas, an AI Engineer.",
    "bye": "Goodbye! Have a great day!",
}

class Chatbot:
    def __init__(self, root):
        self.root = root
        root.title("Shabd Chatbot")
        self.chat = tk.Text(root, width=50, height=20)
        self.chat.pack()
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(side="left")
        tk.Button(root, text="Send", command=self.send).pack(side="right")
        self.entry.bind("<Return>", lambda e: self.send())

    def send(self):
        msg = self.entry.get().strip()
        if not msg: return
        self.chat.insert(tk.END, f"You: {msg}\n")
        reply = RESPONSES.get(msg.lower(), "Sorry, I don't understand. Try 'hello'.")
        self.chat.insert(tk.END, f"Bot: {reply}\n")
        self.entry.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    Chatbot(root)
    root.mainloop()
