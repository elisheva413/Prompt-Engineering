import json
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from utils.prompt_loader import load_system_prompt

load_dotenv()
client = OpenAI()

def generate_cli_command(user_instruction: str) -> str:
    # טוען את הפרומפט המנצח שלנו מהקובץ החיצוני!
    system_prompt = load_system_prompt("prompt4.md")

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={ "type": "json_object" },
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_instruction}
            ],
            temperature=0.0
        )
        
        result_json = json.loads(response.choices[0].message.content)
        return result_json.get("CLI Command", "שגיאה בפענוח ה-JSON")
        
    except Exception as e:
        return f"Error occurred: {e}"

if __name__ == "__main__":
    demo = gr.Interface(
        fn=generate_cli_command,
        inputs=gr.Textbox(lines=2, placeholder="הקלידי פקודה..."),
        outputs=gr.Textbox(label="💻 פקודת ה-CLI שהתקבלה"),
        title="🤖 סוכן CLI חכם - גרסת ייצור (V4)",
        description="ממיר שפה טבעית לפקודות Windows בטוחות. תומך בחסימת סכנות וטיפול בשגיאות."
    )
    demo.launch()