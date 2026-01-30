'''
context

## Homework Challenge: `homework_chunker.py`
**Goal:** Process a list of lines and group them by speaker, even when speakers talk across multiple lines.

**Required Logic:**
1. Track the `current_speaker` using a variable.
2. Detect speaker changes using `.startswith()`.
3. Append text to the active speaker's block until a new speaker is detected.
4. Output should be a list of dictionaries, e.g.: `{"speaker": "Speaker A", "text": "..."}`.
'''



lines = [
    "Speaker A: Welcome to the show.",
    "Today we have a special guest.",
    "Speaker B: Thanks for having me.",
    "I've been traveling a lot lately.",
    "It's been a long journey.",
    "Speaker A: Tell us more about that.",
    "Where have you been?"
]


current_speaker = None
speaker_text = "" 
chunks = [] 


for line in lines:
    if str(line).startswith("Speaker "): 
        if current_speaker:
            chunk = {"speaker": None, "text": None}
            chunk.update({"speaker": current_speaker}) 
            chunk.update({"text": speaker_text}) 
            chunks.append(chunk)
            speaker_text = ""
            current_speaker, first_line = line.split(":", 1)
            speaker_text = first_line.strip()
        else:    
            current_speaker, first_line = line.split(":", 1)
            speaker_text = first_line.strip()
    else:
        speaker_text = speaker_text + " " + line
chunk = {"speaker": None, "text": None}
chunk.update({"speaker": current_speaker}) 
chunk.update({"text": speaker_text}) 
chunks.append(chunk)

print(chunks)

    
