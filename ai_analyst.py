import os
import time
from dotenv import load_dotenv
from google import genai
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def analyze_threat(process_info):
    for attempt in range(3):
        
        process_info['exe'] = process_info.get('exe', 'N/A')
        process_info['pid'] = process_info.get('pid', 'N/A')
        process_info['name'] = process_info.get('name', 'N/A')
        process_info['parent_name'] = process_info.get('parent_name', 'N/A')
        prompt = f"Проаналізуй цей процес і дай оцінку строго в 3 коротких реченнях без зайвого тексту, чи є він потенційною загрозою. {process_info['exe']} {process_info['pid']} {process_info['name']}. Якщо є загроза, починай відповідь строго з [BLOCK], якщо все безпечно - починати з [ALLOW], якщо треба просто звернути увагу - [WARN]. Відповідь повинна бути українською мовою."
        try:
            response = client.models.generate_content(model="gemini-3.6-flash", contents=prompt)
            return response.text
        except Exception as e:
            if "503" in str(e):
                print(f"Service unavailable (attempt {attempt + 1}/3): {e}. Retrying...")
                time.sleep(5 * (attempt + 1))
            elif "429" in str(e):
                print(f"Rate limit exceeded (attempt {attempt + 1}/3): {e}. Retrying...")
                time.sleep(10 * (attempt + 1))
            else:
                print(f"Error analyzing threat (attempt {attempt + 1}/3): {e}. Retrying...")
                time.sleep(5 * (attempt + 1))
            
    print("Max retries reached. Returning error message.")
    return "Помилка при аналізі загрози."
if __name__ == "__main__":
    sample_process_info = {
        "name": "suspicious_process.exe",
        "pid": 1234
    }
    analysis_result = analyze_threat(sample_process_info)
    print("Analysis Result:")
    print(analysis_result)  
    #ai_verdict = analyze_threat({"name": "suspicious_process.exe", "pid": 1234, "exe": "C:\\path\\to\\suspicious_process.exe"})
    #print("AI Verdict:")
    #print(ai_verdict)
#for m in client.models.list():
    #print(f"Model ID: {m.name}, Description: {m.description}, Version: {m.version}")