import pyautogui
import time
import pyperclip
from openai import OpenAI




# client = OpenAI(
#   api_key="<Your Key Here>",
# )

# def is_last_message_from_sender(chat_log, sender_name="Rohan Das"):
#     # Split the chat log into individual messages
#     messages = chat_log.strip().split("/2024] ")[-1]
#     if sender_name in messages:
#         return True 
#     return False
    
    

#     # Step 1: Click on the chrome icon at coordinates (1639, 1412)
# pyautogui.click(1639, 1412)

time.sleep(1)  # Wait for 1 second to ensure the click is registered
for i in range(1,101):
    sc=str(i)+"). Sorrrrryyyy 😭"
    pyperclip.copy(sc)
    # Step 2: Drag the mouse from (1003, 237) to (2187, 1258) to select the text
    pyautogui.click(745,971)

    # Step 3: Copy the selected text to the clipboard
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(1)  # Wait for 1 second to ensure the copy command is completed
    pyautogui.click(1832, 976)
    # Step 4: Retrieve the text from the clipboard and store it in a variable
    

    # Print the copied text to verify
ihb