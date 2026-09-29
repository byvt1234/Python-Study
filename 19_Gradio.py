"""
from dotenv import load_dotenv
import os
from openai import OpenAI
import gradio as gr


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=api_key)

example = {
    "product_name": [
        "초강력 텀블러",
        "번개 충전기",
        "구름 베개",
        "괴물 청소기",
        "집중왕 스탠드"
    ],

    "details": [
        "스테인리스 이중 진공 구조로 음료의 온도를 최대 24시간 유지하는 텀블러",
        "스마트폰과 노트북을 빠르게 충전할 수 있는 65W 고속 충전기",
        "목과 머리의 형태에 맞게 변형되어 편안한 수면을 돕는 메모리폼 베개",
        "강력한 흡입력과 가벼운 무게를 갖춘 무선 진공청소기",
        "사용 환경에 따라 밝기와 색온도를 조절할 수 있는 LED 책상 스탠드"
    ],

    "tone_and_manner": [
        "재밌게",
        "과장스럽게",
        "감성적으로",
        "강렬하고 과장스럽게",
        "재밌고 친근하게"
    ],

    "ad": [
        "아침에 넣은 얼음이 퇴근할 때까지 야근합니다!",
        "충전기를 꽂는 순간, 배터리가 번개보다 빠르게 살아난다!",
        "오늘 하루의 피로, 구름 위에 살며시 내려놓으세요.",
        "먼지가 도망갈 틈도 없다, 집안 먼지의 천적 등장!",
        "공부하기 싫은 마음까지 환하게 밝혀드립니다!"
    ]
}

def build_fewshot():
    product_examples = example["product_name"]
    details_examples = example["details"]
    tone_examples = example["tone_and_manner"]
    ad_examples = example["ad"]
    fewshot_message = []

    for product, details, tone, ad in zip(
        product_examples,
        details_examples,
        tone_examples,
        ad_examples
    ):
        user_content = (
            f"제품 이름: {product}\n"
            f"제품 내용: {details}\n"
            f"광고 스타일: {tone}"
        )
        fewshot_message.append({
            "role": "user",
            "content": user_content
        })

        fewshot_message.append({
            "role": "assistant",
            "content": ad
        })

    return fewshot_message


def ad_text_chatgpt(product_name, details, tone_and_manner):
    system_instruction = (
        "당신은 전문 광고문구 생성 애플리케이션입니다.\n"
        f"입력된 {product_name}, {details}, {tone_and_manner}을 고려해서 광고 문구를 한문장으로 작성하세요"
        "설명, 부연 설명, 따옴표, 제목을 추가하지 마세요.\n"
        "광고 문구만 출력하세요."
    )

    fewshot_message = build_fewshot()

    user_message = (
        f"제품 이름: {product_name}\n"
        f"제품 내용: {details}\n"
        f"광고 스타일: {tone_and_manner}"
    )


    messages = [
            {
                "role": "developer",
                "content": system_instruction
            },
            *fewshot_message,
            {
                "role": "user",
                "content": user_message
            }
        ]

    try:
            response = client.responses.create(
                model="gpt-5-nano",
                input=messages,
                reasoning={ "effort": "low" },
                max_output_tokens=500
            )
    
            ad_text = response.output_text.strip()
            if not ad_text:
                return "광고 문구가 생성되지 않았습니다 다시 시도해주세요."
    
            return ad_text
    
    except Exception as e:
            print(f'OpenAI API 오류: {e}')
            return f'광고 문구 생성 중 중 오류가 발생했습니다: {e}'


def gradio_ad_create(product_name, details, tone_and_manner):
    if product_name is None or not product_name.strip():
        return "제품 이름을 입력하세요."
    if details is None or not details.strip():
        return "제품 상세 내용을 입력해주세요."
    if tone_and_manner is None or not tone_and_manner.strip():
         return "광고 문구 스타일을 선택해주세요."


    return ad_text_chatgpt(product_name, details, tone_and_manner)


with gr.Blocks() as demo:
    gr.Markdown('광고 문구 생성 앱')
    product_name_input = gr.Textbox(
        label="제품 이름을 입력하세요", placeholder="여기에 제품 이름을 입력하세요", lines=3
    )
    details_input = gr.Textbox(
        label="제품 상세 설명을 입력하세요", placeholder="여기에 내용을 입력하세요.", lines=3
    )
    tone_and_manner_input = gr.Dropdown(
        choices=["재밌게", "과장스럽게", "참신하게", '고급스럽게', '센스있게', '신선하게', '전문성있게'], value="재밌게", label="광고 문구 스타일을 선택하세요"
    )
    ad_button = gr.Button("광고 문구 생성")
    output_ad_text = gr.Textbox(
         label="광고 문구 생성 결과", placeholder="생성 결과가 여기에 표시됩니다.", lines=5, interactive=False
    )
    ad_button.click(
         fn=gradio_ad_create, inputs=[product_name_input, details_input, tone_and_manner_input], outputs=output_ad_text
    )

demo.launch()
"""

import os
import gradio as gr
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv("AD_API_URL")

def generate_ad(product_name, details, tone_and_manner):
    product_name = (product_name or "").strip()
    details = (details or "").strip()
    tone_and_manner = tone_and_manner or []

    if not product_name:
        return "제품 이름을 입력하세요", []
    if not details:
        return "제품의 주요 내용을 입력하세요", []
    if not tone_and_manner:
        return "광고 문구의 느낌을 한 개 이상 선택하세요", []

    request_data = {
        "product_name": product_name,
        "details": details,
        "tone_and_manner": ",".join(tone_and_manner)
    }

    try:
        response = requests.post(API_URL, json=request_data, timeout=60)
        response.raise_for_status()
        result = response.json()

        ad = result.get("ad", "")
        datas = result.get("datas", [])

        if not ad:
            return "서버에서 광고 문구를 받지 못했습니다"

        processed_datas = [
            [
                data.get("product_name", ""),
                data.get("details", ""),
                data.get("tone_and_manner", ""),
                data.get("ad", "")
            ] for data in datas
        ]
        return ad, processed_datas

    except requests.exceptions.ConnectionError:
        return "FastAPI 서버에 연결할 수 없습니다."
    except requests.exceptions.Timeout:
        return "서버의 응답 시간이 초과되었습니다."
    except requests.exceptions.HTTPError as e:
        try:
            error_data = e.response.json()
            detail = error_data.get("detail", "서버 요청 처리 중 오류가 발생했습니다.")
        except ValueError:
            detail = "서버 요청 처리 중 오류가 발생했습니다."
        return f'서버 오류: {detail}'
    except Exception as e:
        print(f'알 수 없는 오류: {e}')


with gr.Blocks(title="AI 광고 문구 생성기") as demo:
    gr.Markdown(
    """
    # AI 광고 문구 생성기
    제품의 이름과 주요 특징을 입력하고 원하는 광고 분위기를 선택하세요.
    AI가 입력 내용을 분석하여 한 문장의 광고 문구를 생성합니다.
    """
    )
    with gr.Row():
        product_input = gr.Textbox(label="제품 이름", placeholder="제품 이름을 입력하세요")
        details_input = gr.Textbox(label="주요 내용", placeholder="제품의 특징과 장점을 입력하세요")

    tone_options = gr.CheckboxGroup(label="광고 문구의 느낌",
                                    choices=["재밌게", "과장스럽게", "참신하게", "고급스럽게",
                                             "센스있게", "신선하게", "전문성있게"], value=["참신하게"])

    generate_button = gr.Button("광고 문구 생성하기", variant="primary")
    output_ad = gr.Textbox(label="생성된 광고 문구", lines=3, interactive=False)
    output_table = gr.DataFrame(label="최근 생성 데이터", headers=["제품 이름", "주요 내용", "광고 문구의 느낌", "생성된 광고 문구"], datatype=["str", "str", "str", "str"], wrap=True, interactive=False)

    generate_button.click(fn=generate_ad, inputs=[product_input, details_input, tone_options], outputs=[output_ad, output_table])

    demo.launch()