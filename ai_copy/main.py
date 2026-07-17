import os


from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client=OpenAI(api_key=os.getenv("AI_API_KEY"))
MODEL = "gpt-4o-mini"

SYSTEM_PROMPT = """Ти - професійний SMM-копірайтер. Пишеш українською.
Тексти живі, без канцеляриту. Не вигадуй факти про продукт.
Коли користувач просить щось змінити - переписуй ОСТАННІЙ пост,
а не створюй новий з нуля, і виводь лише готовий текст."""
platform_name, platform_prompt = choose_platform()
SYSTEM_PROMPT = BASE_RULES + "\n" + platform_prompt

def choose_platform() -> tuple[str, str]:
    print("Для якої соцмережі пишемо?")
    for key, (name, _) in PLATFORMS.items():
        print(f"  {key}. {name}")
    while True:
        choice = input("Ваш вибір: ").strip()
        if choice in PLATFORMS:
            return PLATFORMS[choice]
        print("Введіть 1, 2 або 3.")

def ask(history: list[dict], text: str) -> str:
    """Додає репліку в історію, питає модель і запам'ятовує відповідь"""
    history.append({"role": "user", "content": text})
    response = client.chat.completions.create(
        model=MODEL,
        messages=history
    )
    BASE_RULES = """Ти - професійний SMM-копірайтер. Пишеш українською.
    Тексти живі, без канцеляриту. Не вигадуй факти про продукт.
    Коли користувач просить щось змінити - переписуй ОСТАННІЙ пост,
    а не створюй новий з нуля, і виводь лише готовий текст."""

    PLATFORMS: dict[str, tuple[str, str]] = {
        "1": ("Instagram", """Платформа: Instagram.
    Чіпляючий перший рядок, 2-3 короткі абзаци, заклик до дії,
    4-6 емодзі, рівно 5 хештегів у кінці. До 600 знаків."""),
        "2": ("TikTok", """Платформа: TikTok.
    Сценарій відео до 30 секунд: ХУК у перші 2 секунди,
    далі 3-4 сцени у форматі [Сцена 1] ..., наприкінці - несподіванка
    або заклик. 3 трендові хештеги."""),
        "3": ("Telegram", """Платформа: Telegram-канал.
    Пост-замітка: перший рядок - заголовок, тон розмовний,
    1-3 емодзі, без хештегів, до 700 знаків.
    Наприкінці - питання до читачів."""),
    }
    answer = response.choices[0].message.content
    history.append({"role": "assistant", "content": answer})
    return answer


history = [{"role": "system", "content": SYSTEM_PROMPT}]

while True:
    user_input = input("user: ").strip()
    print(f"\nCopywritter:\n{ask(history, user_input)}\n")

    prompt = SYSTEM_PROMPT
responses = client.chat.completions.create(
    model=MODEL,
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": input("user: ")}


    ]
)
print(responses.choices[0].message.content)