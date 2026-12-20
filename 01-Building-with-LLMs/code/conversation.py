from ollama import chat

model = 'phi3:mini'
greeting ='Type anything to start the conversation with the mpdel> '
prompt = input(greeting)

content = ''
messages = [
    { 'role': 'system', 'content': 'You are helpful assistant that remembers the user\'s name and use it in the conversation. '},
    { 'role': 'user', 'content': 'My name is Alice. '},
    { 'role': 'user', 'content': prompt}
]